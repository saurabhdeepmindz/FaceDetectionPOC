"""
@file     tests/api/reset_app_kit.py
@module   Tests
@description
  A small app of the reset routes on memory stores.
  In plain words: ResetKit builds the two services, the router and a fake sign-in (the header X-Test-User names the signed-in person); used by the route tests and the chain test.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-07
@contract C-LGN01-10, C-LGN01-11
"""
import asyncio
import uuid
from datetime import UTC, datetime

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.auth.reset_requests_router import build_reset_requests_router
from apps.admin_api.routers.users import build_users_router
from libs.accounts import (
    AccountInvitationService,
    AccountInviteService,
    AccountMfaResetService,
    AccountRemoveService,
    AccountRoleService,
    AccountStatusService,
    AccountUnlockService,
    ApproverRulePolicy,
    InvitationLinkService,
    ResetApprovalService,
    ResetListService,
    ResetRequestService,
    UserListService,
)
from libs.accounts.repositories.reset_request.fakes import MemoryResetRequests
from libs.accounts.services.test_invitation_link_service import MemoryLinks
from libs.cache import InMemoryCacheStore, RateLimitService
from libs.common import FakeClock, Principal, SecureTokenService, UnauthorizedException
from libs.database import IdempotencyGuard, IdempotencyService
from libs.database.repositories.idempotency_key.idempotency_key_fakes import InMemoryIdempotencyRepository
from tests.security.helpers.memory_account_stores import MemoryUsers

URL = "/admin/v1/auth/reset-requests"
TENANT = uuid.UUID("aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa")
OTHER = uuid.UUID("bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb")


class OneUnit:
    """Runs the steps like the real unit of work: a failure puts the request and link stores back as they were."""

    def __init__(self, undo=None):
        self._undo = undo

    async def run(self, scope, steps):
        back = self._undo() if self._undo else None
        try:
            return [await step(None) for step in steps]
        except BaseException:
            if back:
                back()
            raise


class Audit:
    def __init__(self):
        self.events = []

    async def record_reset_request(self, target, tenant):
        self.events.append(("requested", target))

    async def record_approval(self, actor, target, tenant):
        self.events.append(("approved", target))

    async def record_approval_refused(self, actor, target, tenant):
        self.events.append(("refused", target))

    async def record_unlock(self, actor, target, tenant):
        self.events.append(("unlocked", target))

    async def record_disable(self, actor, target, tenant):
        self.events.append(("disabled", target))

    async def record_enable(self, actor, target, tenant):
        self.events.append(("enabled", target))

    async def record_invite(self, actor, target, tenant, role):
        self.events.append(("invited", target))

    async def record_invite_resent(self, actor, target, tenant):
        self.events.append(("invite_resent", target))

    async def record_invite_cancelled(self, actor, target, tenant):
        self.events.append(("invite_cancelled", target))

    async def record_role_change(self, actor, target, tenant, old, new):
        self.events.append(("role_changed", target, old, new))

    async def record_removal(self, actor, target, tenant, role):
        self.events.append(("removed", target, role))

    async def record_mfa_reset(self, actor, target, tenant):
        self.events.append(("mfa_reset", target))


class EndedSessions:
    """Stands in for the session store: remembers whose sessions were ended."""

    def __init__(self):
        self.ended = []

    async def end_all_for_user(self, user_id, now):
        self.ended.append(user_id)
        return 1


class ResetKit:
    """`ask(name, kind)` and `approve(request_id, as_user, key)` call the routes; `people` holds the accounts."""

    def __init__(self, mail_ok=True):
        self.clock = FakeClock(datetime(2026, 12, 8, 9, tzinfo=UTC))
        self.users, self.requests, self.links, self.audit, self.mails = MemoryUsers(), MemoryResetRequests(), MemoryLinks(), Audit(), []
        self.mail_ok = mail_ok
        tokens = SecureTokenService()
        self.issuer = InvitationLinkService(self.links, tokens, self.clock)

        async def send(person, raw, kind):
            self.mails.append((person.username, raw, kind))
            return self.mail_ok

        asks = ResetRequestService(OneUnit(), lambda s: (self.requests, self.users), RateLimitService(InMemoryCacheStore()), self.audit, self.clock)
        approvals = ResetApprovalService(OneUnit(self._snapshot), lambda s: (self.requests, self.users, self.issuer), ApproverRulePolicy(), send, self.audit, self.clock)
        guard = IdempotencyGuard(IdempotencyService(InMemoryIdempotencyRepository(), self.clock))

        async def principal_of(request: Request) -> Principal:
            who = request.headers.get("X-Test-User")
            row = self.users.rows.get(uuid.UUID(who)) if who else None
            if row is None:
                raise UnauthorizedException()
            return Principal(kind="user", subject_id=str(row.id), tenant_id=str(row.tenant_id) if row.tenant_id else None, role=int(row.role_code))

        self.sessions = EndedSessions()
        status = AccountStatusService(OneUnit(), lambda s: (self.users, self.sessions), ApproverRulePolicy(), self.audit, self.clock)
        self.invite_mail_ok = True
        self.invites = []

        async def send_invite(address, raw):
            self.invites.append((address, raw))
            return self.invite_mail_ok

        inviter = AccountInviteService(OneUnit(self._invite_snapshot), lambda s: (self.users, self.issuer), send_invite, lambda: "random-hash", self.audit)
        roles = AccountRoleService(OneUnit(), lambda s: (self.users, self.sessions), ApproverRulePolicy(), self.audit, self.clock)
        invitations = AccountInvitationService(OneUnit(), lambda s: (self.users, self.issuer), ApproverRulePolicy(), send_invite, self.audit)
        remover = AccountRemoveService(OneUnit(), lambda s: (self.users, self.sessions), ApproverRulePolicy(), self.audit, self.clock)
        factor = AccountMfaResetService(OneUnit(self._invite_snapshot), lambda s: (self.users, self.sessions, self.issuer), ApproverRulePolicy(), send, self.audit, self.clock)
        self.app = FastAPI()
        ErrorPresenter.register(self.app)
        unlocker = AccountUnlockService(OneUnit(), lambda s: (self.requests, self.users), ApproverRulePolicy(), self.audit)
        self.app.include_router(build_users_router(UserListService(OneUnit(), lambda s: self.users, ApproverRulePolicy()), unlocker, principal_of, status, inviter, roles, invitations, remover, factor))
        self.app.include_router(build_reset_requests_router(asks, approvals, principal_of, guard, ResetListService(OneUnit(), lambda s: (self.requests, self.users), ApproverRulePolicy(), self.clock),
                                                         AccountUnlockService(OneUnit(), lambda s: (self.requests, self.users), ApproverRulePolicy(), self.audit)))

    def _invite_snapshot(self):
        before = set(self.users.rows)
        links = set(self.links.rows)

        def back():
            for k in set(self.users.rows) - before:
                del self.users.rows[k]
            for k in set(self.links.rows) - links:
                del self.links.rows[k]
        return back

    def _snapshot(self):
        copy = {k: (v.state, v.decided_at, v.approver_id) for k, v in self.requests.rows.items()}
        link_copy = {k: (v.cancelled_at, v.used_at) for k, v in self.links.rows.items()}

        def back():
            for k, (state, at, who) in copy.items():
                self.requests.rows[k].state, self.requests.rows[k].decided_at, self.requests.rows[k].approver_id = state, at, who
            for k in set(self.links.rows) - set(link_copy):
                del self.links.rows[k]
            for k, (c, u) in link_copy.items():
                self.links.rows[k].cancelled_at, self.links.rows[k].used_at = c, u
        return back

    def person(self, name, role, tenant=None, status="active"):
        row = self.users.add(name, "h", role=str(role), status=status)
        row.tenant_id = tenant
        return row

    async def _call(self, method, path, **kw):
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app), base_url="http://t") as c:
            return await c.request(method, path, **kw)

    def ask(self, username, kind=None, source=None):
        body = {"username": username} if kind is None else {"username": username, "kind": kind}
        return asyncio.run(self._call("POST", URL, json=body, headers={"X-Forwarded-For": source} if source else {}))

    def approve(self, request_id, as_user=None, key="key-12345678"):
        headers = {} if key is None else {"Idempotency-Key": key}
        if as_user is not None:
            headers["X-Test-User"] = str(as_user.id)
        return asyncio.run(self._call("POST", f"{URL}/{request_id}/approve", headers=headers))

    def user_list(self, as_user=None):
        headers = {} if as_user is None else {"X-Test-User": str(as_user.id)}
        return asyncio.run(self._call("GET", "/admin/v1/users", headers=headers))

    def unlock_user(self, user_id, as_user=None):
        headers = {} if as_user is None else {"X-Test-User": str(as_user.id)}
        return asyncio.run(self._call("POST", f"/admin/v1/users/{user_id}/unlock", headers=headers))

    def set_state(self, user_id, action, as_user=None):
        headers = {} if as_user is None else {"X-Test-User": str(as_user.id)}
        return asyncio.run(self._call("POST", f"/admin/v1/users/{user_id}/{action}", headers=headers))

    def invite(self, body, as_user=None):
        headers = {} if as_user is None else {"X-Test-User": str(as_user.id)}
        return asyncio.run(self._call("POST", "/admin/v1/users", json=body, headers=headers))

    def invitation(self, user_id, action, as_user=None):
        headers = {} if as_user is None else {"X-Test-User": str(as_user.id)}
        return asyncio.run(self._call("POST", f"/admin/v1/users/{user_id}/invitation/{action}", headers=headers))

    def remove_user(self, user_id, as_user=None):
        headers = {} if as_user is None else {"X-Test-User": str(as_user.id)}
        return asyncio.run(self._call("DELETE", f"/admin/v1/users/{user_id}", headers=headers))

    def reset_mfa(self, user_id, as_user=None):
        headers = {} if as_user is None else {"X-Test-User": str(as_user.id)}
        return asyncio.run(self._call("POST", f"/admin/v1/users/{user_id}/reset-mfa", headers=headers))

    def set_role(self, user_id, role, as_user=None):
        headers = {} if as_user is None else {"X-Test-User": str(as_user.id)}
        return asyncio.run(self._call("POST", f"/admin/v1/users/{user_id}/role", json={"role": role}, headers=headers))

    def unlock(self, request_id, as_user=None):
        headers = {} if as_user is None else {"X-Test-User": str(as_user.id)}
        return asyncio.run(self._call("POST", f"{URL}/{request_id}/unlock", headers=headers))

    def listing(self, as_user=None):
        headers = {} if as_user is None else {"X-Test-User": str(as_user.id)}
        return asyncio.run(self._call("GET", URL, headers=headers))

    def open_request(self, person):
        return next(r for r in self.requests.rows.values() if r.user_id == person.id and r.state == "pending")
