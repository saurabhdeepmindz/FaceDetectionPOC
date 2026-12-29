"""
@file     tests/api/tenant_app_kit.py
@module   Tenant administration
@description
  Test kit of the tenant routes.
  In plain words: the real services with in-memory stores; a write counts only when the unit of work commits.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-12
"""
import asyncio
import uuid
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.dependencies.platform_role_dependency import PlatformRoleDependency
from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.tenants import build_tenants_router
from libs.access import RolePermissionPolicy
from libs.common import ConflictException, FakeClock, Principal, RoleCode, UnauthorizedException
from libs.database import IdempotencyGuard, IdempotencyService
from libs.database.repositories.idempotency_key.idempotency_key_fakes import InMemoryIdempotencyRepository
from libs.database.services.unit_of_work_fakes import FakeSessionFactory
from libs.database.services.unit_of_work_service import UnitOfWorkService
from libs.tenants import (
    FirstAdminPort,
    FirstAdminRef,
    InvitationService,
    OnboardingService,
    TenantAllowanceService,
    TenantFeaturesService,
    TenantLifecycleService,
    TenantListService,
    TenantRepository,
)
from libs.tenants.repositories.allowance import AllowanceRepository
from libs.tenants.repositories.tenant_features import TenantFeaturesRepository
from libs.tenants.repositories.tenant_limits.contract import TenantLimitsRepository

GOOD = {
    "name": "Alpha Industries", "short_code": "ALPHA", "primary_contact": "R. Menon", "delivery_type": "cloud_hosted", "region": "ap-south-1",
    "requests_per_minute": 60, "monthly_allowance": 300000, "admin_name": "Asha Rao", "admin_email": "asha@example.com",
}
SUPER = {"X-Test-Role": str(int(RoleCode.PLATFORM_SUPER_ADMIN))}


class TenantKit:
    """One app with the tenant routes; `factory.committed` holds what a committed unit of work wrote."""

    def __init__(self, mail_ok=True, race=False, fail_admin=False):
        self.factory, self.mail_ok, self.race, self.fail_admin = FakeSessionFactory(), mail_ok, race, fail_admin
        self.mails, self.audits, self.accepted, self.issued, self.listed = [], [], set(), 0, []
        self.limit_rows, self.ended = {}, []
        self.features, self.usage, self.raised = {}, {}, set()
        uow = UnitOfWorkService(self.factory)
        admins = lambda s: _Admins(self, s)
        invitations = InvitationService(uow, admins, self._send, self._audit)
        onboarding = OnboardingService(uow, lambda s: _Tenants(self, s), lambda s: _Limits(s), admins, invitations, self._audit, FakeClock(datetime(2026, 12, 7, 10, tzinfo=UTC)))
        guard = IdempotencyGuard(IdempotencyService(InMemoryIdempotencyRepository(), FakeClock(datetime(2026, 12, 7, 10, tzinfo=UTC))))
        roles = PlatformRoleDependency(RolePermissionPolicy())

        async def principal_of(request: Request) -> Principal:
            code = request.headers.get("X-Test-Role")
            if code is None:
                raise UnauthorizedException("no session")
            return Principal(kind="user", subject_id="super-1", tenant_id=None, role=RoleCode(int(code)))

        self.app = FastAPI()
        ErrorPresenter.register(self.app)
        self.app.include_router(build_tenants_router(onboarding, invitations, roles, principal_of, guard, listing=TenantListService(uow, lambda s: _Tenants(self, s)),
                                                  lifecycle=TenantLifecycleService(uow, lambda s: _Tenants(self, s), lambda s: _Limits(s, self), self._audit, end_sessions=self._end),
                                                  features=TenantFeaturesService(uow, lambda s: _Tenants(self, s), lambda s: _Features(self), self._audit),
                                                  allowance=TenantAllowanceService(uow, lambda s: _Tenants(self, s), lambda s: _Limits(s, self), lambda s: _Allowance(self), FakeClock(datetime(2026, 12, 7, 10, tzinfo=UTC))),
                                                  console_base_url="https://console.example.org/"))

    async def _send(self, email, raw):
        self.mails.append((email, raw))
        return self.mail_ok

    async def _end(self, session, tenant_id):
        self.ended.append(tenant_id)
        return 3

    async def _audit(self, actor, target, tenant_id, details):
        self.audits.append((actor, target, tenant_id, details))

    def committed(self, kind):
        return [obj for k, obj in self.factory.committed if k == kind]

    def post(self, body=None, headers=None, key="key-00000001"):
        return asyncio.run(self._call("POST", "/admin/v1/tenants", json=GOOD if body is None else body, headers={"Idempotency-Key": key, **(SUPER if headers is None else headers)}))

    def seed(self, status="active", code="ALPHA", limits=(60, 300000)):
        """Puts one tenant (and its limits) in the store; returns it."""
        tenant = SimpleNamespace(id=uuid.uuid4(), display_no=1, name="Alpha Industries", short_code=code, status=status, keep_months=12, offboarded_at=None, usage_retain_until=None, delivery_type="cloud_hosted", region="ap-south-1", primary_contact="R. Menon", created_at=datetime(2026, 12, 7, tzinfo=UTC))
        self.factory.committed.append(("tenant", tenant))
        if limits:
            self.limit_rows[tenant.id] = SimpleNamespace(requests_per_minute=limits[0], monthly_allowance=limits[1])
        return tenant

    def call(self, method, path, body=None, headers=None):
        return asyncio.run(self._call(method, "/admin/v1/tenants" + path, json=body, headers=SUPER if headers is None else headers))

    def listing(self, query="", headers=None):
        return asyncio.run(self._call("GET", "/admin/v1/tenants" + query, headers=SUPER if headers is None else headers))

    def resend(self, tenant_id, headers=None):
        return asyncio.run(self._call("POST", f"/admin/v1/tenants/{tenant_id}/invitation/resend", headers=SUPER if headers is None else headers))

    def link(self, tenant_id, headers=None):
        return asyncio.run(self._call("POST", f"/admin/v1/tenants/{tenant_id}/invitation/link", headers=SUPER if headers is None else headers))

    def parallel(self, bodies_and_keys):
        async def run():
            async with self._client() as c:
                return await asyncio.gather(*(c.post("/admin/v1/tenants", json=b, headers={"Idempotency-Key": k, **SUPER}) for b, k in bodies_and_keys))
        return asyncio.run(run())

    def _client(self):
        return httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app), base_url="https://testserver")

    async def _call(self, method, url, **kw):
        async with self._client() as c:
            return await c.request(method, url, **kw)


class _Tenants(TenantRepository):
    def __init__(self, kit, session):
        self.kit, self.session = kit, session

    async def list_page(self, search, status, offset, limit):
        self.kit.listed.append((search, status, offset, limit))
        everyone = [*self.kit.committed("tenant")]
        return everyone[offset:offset + limit], len(everyone)

    async def get_by_id(self, tid):
        return next((t for t in self.kit.committed("tenant") if t.id == tid), None)

    async def set_keep_months(self, tid, months):
        tenant = await self.get_by_id(tid)
        if tenant is None:
            return False
        tenant.keep_months = months
        if getattr(tenant, "offboarded_at", None) is not None:
            tenant.usage_retain_until = tenant.offboarded_at + timedelta(days=30 * months)
        return True

    async def update_status(self, tid, current, target, keep_months=12):
        tenant = await self.get_by_id(tid)
        if tenant is None or tenant.status != current:
            return False
        tenant.status = target
        if target == "offboarded":
            tenant.offboarded_at = datetime.now(UTC)
            tenant.usage_retain_until = datetime.now(UTC) + timedelta(days=30 * keep_months)
        return True

    async def get_by_short_code_ci(self, code):
        mine = [o for k, o in self.session.pending if k == "tenant"]
        return next((t for t in [*self.kit.committed("tenant"), *mine] if t.short_code.lower() == code.lower()), None)

    async def insert(self, tenant):
        if self.kit.race:
            raise ConflictException("taken")
        tenant.id = uuid.uuid4()
        self.session.pending.append(("tenant", tenant))
        return tenant

    async def hard_delete(self, tid):
        tenant = await self.get_by_id(tid)
        if tenant is None:
            return -1
        self.kit.factory.committed = [(k, o) for k, o in self.kit.factory.committed if not (k == "tenant" and o.id == tid)]
        self.kit.limit_rows.pop(tid, None)
        return 1


class _Limits(TenantLimitsRepository):
    def __init__(self, session, kit=None):
        self.session, self.kit = session, kit

    async def get(self, tenant_id):
        return self.kit.limit_rows.get(tenant_id) if self.kit else None

    async def update(self, tenant_id, requests_per_minute, monthly_allowance):
        row = self.kit.limit_rows.get(tenant_id) if self.kit else None
        if row is None:
            return False
        row.requests_per_minute, row.monthly_allowance = requests_per_minute, monthly_allowance
        return True

    async def create(self, limits):
        self.session.pending.append(("limits", limits))
        return limits


class _Admins(FirstAdminPort):
    def __init__(self, kit, session):
        self.kit, self.session = kit, session

    async def create_first_admin(self, tenant_id, name, email):
        if self.kit.fail_admin:
            raise RuntimeError("db down password=hunter2")
        user = uuid.uuid4()
        self.session.pending.append(("admin", (user, tenant_id, email)))
        return user

    async def issue_invitation(self, user_id):
        self.kit.issued += 1
        return f"raw-{self.kit.issued}"

    async def cancel_open_invitations(self, user_id):
        return 0

    async def find_first_admin(self, tenant_id):
        found = next((a for a in self.kit.committed("admin") if a[1] == tenant_id), None)
        return FirstAdminRef(found[0], found[2]) if found else None

    async def invitation_state(self, tenant_id, user_id):
        return "accepted" if user_id in self.kit.accepted else "pending"


class _Features(TenantFeaturesRepository):
    def __init__(self, kit):
        self.kit = kit

    async def switches(self, tenant_id):
        mine = self.kit.features.get(tenant_id, {})
        return {"infrared": mine.get("infrared", False), "standalone_liveness": mine.get("standalone_liveness", False)}

    async def set_many(self, tenant_id, switches):
        self.kit.features.setdefault(tenant_id, {}).update(switches)


class _Allowance(AllowanceRepository):
    def __init__(self, kit):
        self.kit = kit

    async def candidates(self, month):
        return []

    async def raise_flag(self, tenant_id, month):
        return True

    async def used(self, tenant_id, month):
        return self.kit.usage.get(tenant_id, 0)

    async def is_raised(self, tenant_id, month):
        return tenant_id in self.kit.raised
