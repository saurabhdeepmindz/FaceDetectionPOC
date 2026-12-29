"""
@file     libs/tenants/services/test_onboarding_service.py
@module   Tenant administration
@description
  Tests of OnboardingService.
  In plain words: one unit of work, code check, race, rollback, invitation after commit, audit.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-03
"""
import asyncio
import logging
import uuid

import pytest

from libs.common import ConflictException, TenantScope
from libs.database.services.unit_of_work_fakes import FakeSessionFactory
from libs.database.services.unit_of_work_service import UnitOfWorkService
from libs.tenants import DeliveryType, FirstAdminPort, ShortCodeInUseException, TenantRepository
from libs.tenants.models.new_tenant_model import NewTenant
from libs.tenants.repositories.tenant_limits.contract import TenantLimitsRepository
from libs.tenants.services.invitation_service import InvitationService
from libs.tenants.services.onboarding_service import OnboardingService

SCOPE = TenantScope.platform_wide("super-1")
CMD = NewTenant("Alpha Industries", "ALPHA", "Ravi", DeliveryType.CLOUD_HOSTED, "ap-south-1", 60, 300000, "Asha Rao", "asha@example.com")


class Store:
    """What the fakes write: kept apart so a rollback can be checked."""

    def __init__(self):
        self.tenants, self.limits, self.admins, self.audits, self.mails = [], [], [], [], []


class Tenants(TenantRepository):
    def __init__(self, store, race=False):
        self.s, self.race = store, race

    async def list_page(self, *a): ...
    async def get_by_id(self, tid): ...
    async def update_status(self, *a): ...

    async def set_keep_months(self, *a): ...

    async def hard_delete(self, *a): ...

    async def get_by_short_code_ci(self, code):
        return next((t for t in self.s.tenants if t.short_code.lower() == code.lower()), None)

    async def insert(self, tenant):
        if self.race:
            raise ConflictException("taken")
        tenant.id = uuid.uuid4()
        self.s.tenants.append(tenant)
        return tenant


class Limits(TenantLimitsRepository):
    async def get(self, tenant_id): return None

    async def update(self, tenant_id, requests_per_minute, monthly_allowance): return False

    def __init__(self, store):
        self.s = store

    async def create(self, limits):
        self.s.limits.append(limits)
        return limits


class Admins(FirstAdminPort):
    def __init__(self, store, fail=False):
        self.s, self.fail = store, fail

    async def create_first_admin(self, tenant_id, name, email):
        if self.fail:
            raise RuntimeError("db down: password=hunter2")
        self.s.admins.append((tenant_id, name, email))
        return uuid.uuid4()

    async def issue_invitation(self, user_id):
        return "raw-link"

    async def cancel_open_invitations(self, user_id): ...
    async def find_first_admin(self, tenant_id): ...
    async def invitation_state(self, tenant_id, user_id): ...


def build(store=None, race=False, fail_admin=False, mail_ok=True, audit_error=False):
    store = store or Store()
    factory = FakeSessionFactory()
    uow = UnitOfWorkService(factory)

    async def send(email, raw):
        store.mails.append((email, raw))
        return mail_ok

    async def audit(actor, target, tenant_id, details):
        if audit_error:
            raise RuntimeError("audit store down")
        store.audits.append((actor, target, tenant_id, details))

    admins = lambda _s: Admins(store, fail_admin)
    invitations = InvitationService(uow, admins, send)
    svc = OnboardingService(uow, lambda _s: Tenants(store, race), lambda _s: Limits(store), admins, invitations, audit)
    return svc, store, factory


class TestOnboardingService:
    def test_creates_tenant_limits_and_first_admin_then_invites_and_audits(self):
        """@tc TC-PLT01-002-J02"""
        svc, st, factory = build()
        r = asyncio.run(svc.create_tenant(SCOPE, CMD))
        t = st.tenants[0]
        assert (t.status, t.short_code, t.delivery_type, t.region) == ("active", "ALPHA", "cloud_hosted", "ap-south-1")
        assert (st.limits[0].requests_per_minute, st.limits[0].monthly_allowance) == (60, 300000) and st.limits[0].tenant_id == t.id
        assert st.admins == [(t.id, "Asha Rao", "asha@example.com")] and st.mails == [("asha@example.com", "raw-link")]
        assert r.invitation_sent is True and r.tenant is t and factory.rollbacks == 0

    def test_the_audit_entry_names_who_what_and_no_address_or_link(self):
        """@tc TC-PLT01-002-S07"""
        svc, st, _ = build()
        asyncio.run(svc.create_tenant(SCOPE, CMD))
        actor, target, tid, details = st.audits[0]
        assert actor == "super-1" and target == f"tenant:{tid}" and tid == st.tenants[0].id
        assert details == {"delivery_type": "cloud_hosted", "requests_per_minute": 60, "monthly_allowance": 300000, "invitation_sent": True}
        assert "asha" not in str(details) and "raw-link" not in str(details)

    def test_a_short_code_in_use_in_any_letter_case_is_refused_naming_the_other(self):
        """@tc TC-PLT01-002-P03"""
        svc, st, _ = build()
        asyncio.run(svc.create_tenant(SCOPE, CMD))
        again = NewTenant(**{**CMD.__dict__, "name": "Beta Ltd", "short_code": "alpha"})
        with pytest.raises(ShortCodeInUseException) as caught:
            asyncio.run(svc.create_tenant(SCOPE, again))
        assert caught.value.other_name == "Alpha Industries" and len(st.tenants) == 1

    def test_the_race_of_two_calls_gives_the_same_refusal(self):
        """@tc TC-PLT01-002-S06"""
        svc, st, factory = build(race=True)
        with pytest.raises(ShortCodeInUseException):
            asyncio.run(svc.create_tenant(SCOPE, CMD))
        assert st.limits == [] and factory.rollbacks == 1

    def test_a_failed_first_admin_leaves_nothing_behind_and_no_mail(self):
        """@tc TC-PLT01-002-S05"""
        svc, st, factory = build(fail_admin=True)
        with pytest.raises(Exception) as caught:
            asyncio.run(svc.create_tenant(SCOPE, CMD))
        assert "hunter2" not in str(caught.value) and factory.rollbacks == 1 and st.mails == [] and st.audits == []

    def test_a_mail_failure_keeps_the_tenant_and_says_not_sent(self):
        """@tc TC-PLT01-002-J03"""
        svc, st, _ = build(mail_ok=False)
        r = asyncio.run(svc.create_tenant(SCOPE, CMD))
        assert r.invitation_sent is False and len(st.tenants) == 1 and st.audits[0][3]["invitation_sent"] is False

    def test_a_failed_audit_does_not_undo_the_tenant_but_is_logged(self, caplog):
        """@tc TC-PLT01-002-S07"""
        svc, st, _ = build(audit_error=True)
        with caplog.at_level(logging.ERROR):
            r = asyncio.run(svc.create_tenant(SCOPE, CMD))
        assert r.tenant is st.tenants[0] and "audit entry" in caplog.text
