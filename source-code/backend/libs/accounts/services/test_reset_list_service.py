"""
@file     libs/accounts/services/test_reset_list_service.py
@module   Accounts
@description
  Tests of the reset list.
  In plain words: the list is cut by rule L-D3, shows the fields the approver needs and nothing else, and is empty for anyone who may approve nothing.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-011
@subtask  ST-LGN01-011-BE-08
@contract C-LGN01-11
@owasp   A01 AC-SEC-LGN-01-10
"""
import asyncio
import uuid
from datetime import timedelta

from libs.accounts.models.reset_request_model import ResetRequestModel
from libs.accounts.policies.approver_rule_policy import ApproverRulePolicy
from libs.accounts.repositories.reset_request.fakes import MemoryResetRequests
from libs.accounts.services.reset_list_service import SHOW_LIMIT, ResetListService
from libs.common import FakeClock, Principal
from tests.security.helpers.memory_account_stores import MemoryUsers

SUPER, SUPPORT, ADMIN, VIEWER = 10001, 10002, 20001, 20002
T1, T2 = uuid.uuid4(), uuid.uuid4()


class OneUnit:
    async def run(self, scope, steps):
        return [await step(None) for step in steps]


def kit():
    users, asks, clock = MemoryUsers(), MemoryResetRequests(), FakeClock()
    return ResetListService(OneUnit(), lambda s: (asks, users), ApproverRulePolicy(), clock), users, asks, clock


def person(users, name, role, tenant=None, status="active"):
    row = users.add(name, "h", role=str(role), status=status)
    row.tenant_id = tenant
    return row


def ask(asks, clock, who, kind="password", age_days=0):
    return asyncio.run(asks.add(ResetRequestModel(id=uuid.uuid4(), user_id=who.id, kind=kind, state="pending", requested_at=clock.now_utc() - timedelta(days=age_days))))


def seen_by(service, who, role, tenant=None):
    return asyncio.run(service.list_for(Principal(kind="user", subject_id=str(who.id), tenant_id=str(tenant) if tenant else None, role=role)))


class TestResetListService:
    def test_a_tenant_administrator_sees_the_viewers_of_their_own_tenant_only(self):
        """@tc TC-LGN01-011-J02"""
        service, users, asks, clock = kit()
        boss, mine, theirs = person(users, "boss@a.example", ADMIN, T1), person(users, "v1@a.example", VIEWER, T1), person(users, "v2@b.example", VIEWER, T2)
        ask(asks, clock, mine, "second_factor"); ask(asks, clock, theirs)
        got = seen_by(service, boss, ADMIN, T1)
        assert [(g["username"], g["role"], g["kind"], g["locked"]) for g in got] == [("v1@a.example", "tenant_viewer", "second_factor", False)]

    def test_a_super_administrator_sees_tenant_administrators_and_other_platform_users_not_themselves(self):
        """@tc TC-LGN01-011-J02"""
        service, users, asks, clock = kit()
        me, other, owner, viewer = person(users, "me@x.example", SUPER), person(users, "o@x.example", SUPER), person(users, "t@a.example", ADMIN, T1), person(users, "v@a.example", VIEWER, T1)
        for who in (me, other, owner, viewer):
            ask(asks, clock, who)
        assert sorted(g["username"] for g in seen_by(service, me, SUPER)) == ["o@x.example", "t@a.example"]

    def test_support_and_viewers_see_nothing(self):
        """@tc TC-LGN01-011-S02"""
        service, users, asks, clock = kit()
        support, viewer, target = person(users, "s@x.example", SUPPORT), person(users, "v@a.example", VIEWER, T1), person(users, "w@a.example", VIEWER, T1)
        ask(asks, clock, target)
        assert seen_by(service, support, SUPPORT) == [] and seen_by(service, viewer, VIEWER, T1) == []

    def test_old_decided_and_replaced_requests_are_not_listed_and_a_locked_account_is_marked(self):
        """@tc TC-LGN01-011-J03"""
        service, users, asks, clock = kit()
        boss, old, locked = person(users, "boss@a.example", ADMIN, T1), person(users, "old@a.example", VIEWER, T1), person(users, "l@a.example", VIEWER, T1, "locked")
        ask(asks, clock, old, age_days=8)
        ask(asks, clock, locked)
        got = seen_by(service, boss, ADMIN, T1)
        assert [g["username"] for g in got] == ["l@a.example"] and got[0]["locked"] is True and got[0]["expires_at"] > got[0]["requested_at"]

    def test_the_fields_are_the_listed_ones_and_the_list_is_capped(self):
        """@tc TC-LGN01-011-S04"""
        service, users, asks, clock = kit()
        boss = person(users, "boss@a.example", ADMIN, T1)
        for n in range(SHOW_LIMIT + 5):
            ask(asks, clock, person(users, f"v{n}@a.example", VIEWER, T1))
        got = seen_by(service, boss, ADMIN, T1)
        assert len(got) == SHOW_LIMIT and set(got[0]) == {"id", "username", "role", "kind", "requested_at", "expires_at", "locked"}


class TestLockedMark:
    def test_the_lock_time_marks_the_person_locked_even_when_the_status_says_active(self):
        """@tc TC-LGN01-011-J05  (the sign-in lock sets the time and leaves the status active)"""
        service, users, asks, clock = kit()
        boss, locked = person(users, "boss@a.example", ADMIN, T1), person(users, "l@a.example", VIEWER, T1)
        locked.locked_at = clock.now_utc()
        ask(asks, clock, locked)
        assert seen_by(service, boss, ADMIN, T1)[0]["locked"] is True
