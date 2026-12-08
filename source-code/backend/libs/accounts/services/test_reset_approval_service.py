"""
@file     libs/accounts/services/test_reset_approval_service.py
@module   Accounts
@description
  Tests of the reset approval service.
  In plain words: only the named approver, one link, a second approval refused, the old request refused, mail down undoes everything, refusals are logged.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-011
@subtask  ST-LGN01-011-BE-03
@contract C-LGN01-11
@owasp   A01 AC-SEC-LGN-01-10
"""
import asyncio
import uuid
from datetime import timedelta

import pytest

from libs.accounts.errors.already_decided_exception import AlreadyDecidedException
from libs.accounts.errors.reset_request_not_found_exception import ResetRequestNotFoundException
from libs.accounts.models.reset_request_model import ResetRequestModel
from libs.accounts.policies.approver_rule_policy import ApproverRulePolicy
from libs.accounts.repositories.reset_request.fakes import MemoryResetRequests
from libs.accounts.services.invitation_link_service import InvitationLinkService
from libs.accounts.services.reset_approval_service import ResetApprovalService
from libs.accounts.services.test_invitation_link_service import MemoryLinks
from libs.common import (
    FakeClock,
    ForbiddenException,
    Principal,
    SecureTokenService,
    ServiceUnavailableException,
)
from tests.security.helpers.memory_account_stores import MemoryUsers

SUPER, ADMIN, VIEWER = 10001, 20001, 20002
TENANT, OTHER = uuid.uuid4(), uuid.uuid4()


class OneUnit:
    """Runs the steps; when one fails, writes made since the start are undone (the fake keeps copies)."""

    def __init__(self, undo):
        self._undo = undo

    async def run(self, scope, steps):
        snapshot = self._undo()
        try:
            return [await step(None) for step in steps]
        except BaseException:
            snapshot()
            raise


class Audit:
    def __init__(self):
        self.approved, self.refused = [], []

    async def record_approval(self, actor, target, tenant):
        self.approved.append((actor, target, tenant))

    async def record_approval_refused(self, actor, target, tenant):
        self.refused.append((actor, target, tenant))


def kit(mail_ok=True):
    users, requests, links, clock, audit = MemoryUsers(), MemoryResetRequests(), MemoryLinks(), FakeClock(), Audit()
    sent = []

    def undo():
        copy = {k: (v.state, v.decided_at, v.approver_id) for k, v in requests.rows.items()}
        link_copy = {k: (v.cancelled_at, v.used_at) for k, v in links.rows.items()}
        keys = set(links.rows)

        def back():
            for k, (state, at, who) in copy.items():
                requests.rows[k].state, requests.rows[k].decided_at, requests.rows[k].approver_id = state, at, who
            for k in set(links.rows) - keys:
                del links.rows[k]
            for k, (c, u) in link_copy.items():
                links.rows[k].cancelled_at, links.rows[k].used_at = c, u
        return back

    async def send(person, raw, kind):
        sent.append((person.username, raw, kind))
        return mail_ok

    service = ResetApprovalService(OneUnit(undo), lambda s: (requests, users, InvitationLinkService(links, SecureTokenService(), clock)), ApproverRulePolicy(), send, audit, clock)
    return service, users, requests, links, audit, sent, clock


def person(users, name, role, tenant=None, status="active"):
    row = users.add(name, "h", role=str(role), status=status)
    row.tenant_id = tenant
    return row


def actor(row, role, tenant=None):
    return Principal(kind="user", subject_id=str(row.id), tenant_id=str(tenant) if tenant else None, role=role)


async def ask(requests, target, clock, kind="password", age_days=0):
    return await requests.add(ResetRequestModel(id=uuid.uuid4(), user_id=target.id, kind=kind, state="pending", requested_at=clock.now_utc() - timedelta(days=age_days)))


def approve(service, who, request):
    return asyncio.run(service.approve(who, request.id))


class TestResetApprovalService:
    def test_the_named_approver_approves_and_one_link_goes_to_the_account_address(self):
        """@tc TC-LGN01-011-P01"""
        service, users, requests, links, audit, sent, clock = kit()
        boss, viewer = person(users, "boss@abc.example", ADMIN, TENANT), person(users, "view@abc.example", VIEWER, TENANT)
        req = asyncio.run(ask(requests, viewer, clock, "second_factor"))
        assert approve(service, actor(boss, ADMIN, TENANT), req) == {"approved": True}
        assert req.state == "approved" and req.approver_id == boss.id
        assert [(a, k) for a, _, k in sent] == [("view@abc.example", "second_factor")] and [r.purpose for r in links.rows.values()] == ["mfa_reset"]
        assert audit.approved == [(boss.id, viewer.id, TENANT)] and not audit.refused

    def test_a_second_approval_has_no_second_effect(self):
        """@tc TC-LGN01-011-P02"""
        service, users, requests, links, _, sent, clock = kit()
        boss, viewer = person(users, "boss@abc.example", ADMIN, TENANT), person(users, "view@abc.example", VIEWER, TENANT)
        req = asyncio.run(ask(requests, viewer, clock))
        approve(service, actor(boss, ADMIN, TENANT), req)
        with pytest.raises(AlreadyDecidedException):
            approve(service, actor(boss, ADMIN, TENANT), req)
        assert len(sent) == 1 and len(links.rows) == 1

    def test_an_administrator_of_another_tenant_is_refused_and_it_is_logged(self):
        """@tc TC-LGN01-011-S01"""
        service, users, requests, links, audit, sent, clock = kit()
        stranger, viewer = person(users, "x@other.example", ADMIN, OTHER), person(users, "view@abc.example", VIEWER, TENANT)
        req = asyncio.run(ask(requests, viewer, clock))
        with pytest.raises(ForbiddenException):
            approve(service, actor(stranger, ADMIN, OTHER), req)
        assert req.state == "pending" and not sent and not links.rows and audit.refused == [(stranger.id, viewer.id, TENANT)]

    def test_support_viewer_and_the_person_themselves_are_refused(self):
        """@tc TC-LGN01-011-S02"""
        service, users, requests, _, audit, sent, clock = kit()
        viewer, support = person(users, "view@abc.example", VIEWER, TENANT), person(users, "s@x.example", 10002)
        req = asyncio.run(ask(requests, viewer, clock))
        for who, role, tenant in ((support, 10002, None), (viewer, VIEWER, TENANT)):
            with pytest.raises(ForbiddenException):
                approve(service, actor(who, role, tenant), req)
        assert req.state == "pending" and not sent and len(audit.refused) == 2

    def test_super_admin_approves_for_a_tenant_admin_and_another_super_admin(self):
        """@tc TC-LGN01-011-S01"""
        service, users, requests, _, _, sent, clock = kit()
        one, two, owner = person(users, "a@x.example", SUPER), person(users, "b@x.example", SUPER), person(users, "t@abc.example", ADMIN, TENANT)
        approve(service, actor(one, SUPER), asyncio.run(ask(requests, owner, clock)))
        approve(service, actor(one, SUPER), asyncio.run(ask(requests, two, clock)))
        assert len(sent) == 2

    def test_a_request_older_than_seven_days_is_refused_as_decided(self):
        """@tc TC-LGN01-011-E02"""
        service, users, requests, _, _, sent, clock = kit()
        boss, viewer = person(users, "boss@abc.example", ADMIN, TENANT), person(users, "view@abc.example", VIEWER, TENANT)
        req = asyncio.run(ask(requests, viewer, clock, age_days=8))
        with pytest.raises(AlreadyDecidedException):
            approve(service, actor(boss, ADMIN, TENANT), req)
        assert not sent

    def test_a_replaced_request_is_refused_as_decided(self):
        """@tc TC-LGN01-011-E03"""
        service, users, requests, _, _, _, clock = kit()
        boss, viewer = person(users, "boss@abc.example", ADMIN, TENANT), person(users, "view@abc.example", VIEWER, TENANT)
        old = asyncio.run(ask(requests, viewer, clock))
        asyncio.run(requests.replace_open_for_user(viewer.id, clock.now_utc()))
        with pytest.raises(AlreadyDecidedException):
            approve(service, actor(boss, ADMIN, TENANT), old)

    def test_mail_down_undoes_the_approval_and_the_link(self):
        """@tc TC-LGN01-011-E04"""
        service, users, requests, links, audit, sent, clock = kit(mail_ok=False)
        boss, viewer = person(users, "boss@abc.example", ADMIN, TENANT), person(users, "view@abc.example", VIEWER, TENANT)
        req = asyncio.run(ask(requests, viewer, clock))
        with pytest.raises(ServiceUnavailableException):
            approve(service, actor(boss, ADMIN, TENANT), req)
        assert req.state == "pending" and req.approver_id is None and not links.rows and not audit.approved

    def test_an_unknown_request_is_404(self):
        """@tc TC-LGN01-011-E05"""
        service, users, _, _, _, _, _ = kit()
        boss = person(users, "boss@abc.example", ADMIN, TENANT)
        with pytest.raises(ResetRequestNotFoundException):
            asyncio.run(service.approve(actor(boss, ADMIN, TENANT), uuid.uuid4()))
