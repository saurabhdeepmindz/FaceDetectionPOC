"""
@file     libs/audit/services/test_policy_change_query_service.py
@module   Audit Log Viewer
@description
  Tests of PolicyChangeQueryService with a stand-in read.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-004
@subtask  ST-TEN06-004-BE-05
@owasp   A01 A09
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

from libs.audit import PolicyChange, PolicyChangeQueryService
from libs.common import FakeClock, ForbiddenException, Principal, RoleCode

TENANT = str(uuid.uuid4())
NOW = datetime(2026, 12, 9, 10, tzinfo=UTC)


class FakeUnit:
    def __init__(self):
        self.scopes = []

    async def run(self, scope, steps):
        self.scopes.append(scope)
        for step in steps:
            await step(None)


class FakeRead:
    def __init__(self, rows):
        self.rows, self.args = rows, []

    def __call__(self, session):
        return self

    async def since(self, start, limit):
        self.args.append((start, limit))
        return self.rows


def actor(role=RoleCode.TENANT_ADMIN, tenant=TENANT):
    return Principal(kind="user", subject_id="u-1", tenant_id=tenant, role=role)


def make(rows):
    read = FakeRead(rows)
    return PolicyChangeQueryService(FakeUnit(), read, FakeClock(NOW)), read


def run(c):
    return asyncio.run(c)


class TestPolicyChanges:
    def test_changes_are_listed_for_twelve_months_with_who_what_and_when(self):
        """@tc TC-TEN06-004-P01"""
        rows = [PolicyChange(datetime(2026, 12, 8, 9, 30, tzinfo=UTC), "asha@example.com", "match_threshold", "0.6", "0.7")]
        svc, read = make(rows)
        out = run(svc.list_changes(actor(RoleCode.VIEWER)))
        assert out == {"months": 12, "items": [{"at": "2026-12-08T09:30:00+00:00", "by": "asha@example.com", "field": "match_threshold", "old": "0.6", "new": "0.7"}]}
        assert (NOW - read.args[0][0]).days == 365 and read.args[0][1] == 200
        assert svc._unit.scopes[0].tenant_id == TENANT

    def test_a_person_who_left_shows_no_name(self):
        rows = [PolicyChange(NOW, None, "x", None, "1")]
        assert run(make(rows)[0].list_changes(actor()))["items"][0]["by"] is None

    @pytest.mark.parametrize("role", [RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT])
    def test_platform_people_are_refused(self, role):
        """@tc TC-TEN06-004-S01"""
        with pytest.raises(ForbiddenException):
            run(make([])[0].list_changes(actor(role, tenant=None)))

    def test_no_tenant_is_refused(self):
        with pytest.raises(ForbiddenException):
            run(make([])[0].list_changes(actor(tenant="not-a-uuid")))
