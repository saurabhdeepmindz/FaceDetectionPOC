"""
@file     libs/audit/services/test_platform_audit_read_service.py
@module   Audit
@description
  Tests of the action log of the platform administrators.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT04-007
@subtask  ST-PLT04-007-BE-05
@contract C-PLT04-07
@owasp   A01 A09 AC-SEC-PLT-08-01
"""
import asyncio
from datetime import UTC, datetime

import pytest

from libs.audit import PlatformAuditEntry, PlatformAuditReadService
from libs.audit.services.platform_audit_read_service import shorten
from libs.common import FakeClock, ForbiddenException, InvalidRequestException, Principal

NOW = datetime(2026, 12, 8, 9, tzinfo=UTC)


class Unit:
    async def run(self, scope, steps):
        return [await s(None) for s in steps]


class Repo:
    def __init__(self, rows):
        self.rows, self.asked = rows, []

    async def entries(self, start, end, before_id, limit):
        self.asked.append((start, end, before_id, limit))
        return [r for r in self.rows if before_id is None or r.entry_id < before_id][:limit]


def entry(i, **kw):
    base = dict(entry_id=i, at=NOW, actor_name="root@dm.example", action="admin_action", event="removed", target_name="help@dm.example", target="x", result="ok", tenant_id=None)
    return PlatformAuditEntry(**{**base, **kw})


def service(rows):
    repo = Repo(rows)
    return PlatformAuditReadService(Unit(), lambda s: repo, FakeClock(NOW)), repo


def who(role=10001):
    return Principal(kind="user", subject_id="00000000-0000-4000-8000-000000000001", tenant_id=None, role=role)


class TestPlatformAuditRead:
    def test_entries_come_newest_first_with_shortened_names_and_the_event_name(self):
        """@tc TC-PLT04-007-J10"""
        s, _ = service([entry(3), entry(2, event=None, target_name=None, target="tenant-9")])
        out = asyncio.run(s.read(who(), {}))
        assert [i["id"] for i in out["items"]] == [3, 2] and out["next_before"] is None
        assert out["items"][0] == {"id": 3, "at": NOW.isoformat(), "by": "ro***@dm.example", "action": "removed", "target": "he***@dm.example", "result": "ok"}
        assert out["items"][1]["action"] == "admin_action" and out["items"][1]["target"] == "tenant-9"
        assert "root@dm.example" not in str(out)

    def test_a_page_has_a_cursor_for_the_next_one(self):
        """@tc TC-PLT04-007-J11"""
        s, repo = service([entry(i) for i in range(9, 0, -1)])
        first = asyncio.run(s.read(who(), {"limit": "4"}))
        assert [i["id"] for i in first["items"]] == [9, 8, 7, 6] and first["next_before"] == 6
        second = asyncio.run(s.read(who(), {"limit": "4", "before": "6"}))
        assert [i["id"] for i in second["items"]] == [5, 4, 3, 2] and repo.asked[-1][2] == 6

    def test_the_default_period_is_thirty_days_in_ist(self):
        """@tc TC-PLT04-007-J12"""
        s, repo = service([])
        asyncio.run(s.read(who(), {}))
        start, end, _, _ = repo.asked[0]
        assert start.date().isoformat() == "2026-11-09" and end.date().isoformat() == "2026-12-09" and start.utcoffset().total_seconds() == 19800

    @pytest.mark.parametrize("query", [{"from": "2026-13-01"}, {"to": "x"}, {"from": "2026-12-08", "to": "2026-12-01"}, {"to": "2027-01-01"}, {"from": "2025-01-01"}, {"limit": "0"}, {"limit": "201"}, {"limit": "x"}, {"before": "-1"}])
    def test_a_bad_filter_is_400_and_nothing_is_read(self, query):
        """@tc TC-PLT04-007-J13"""
        s, repo = service([entry(1)])
        with pytest.raises(InvalidRequestException):
            asyncio.run(s.read(who(), query))
        assert repo.asked == []

    def test_support_reads_the_log(self):
        """@tc TC-PLT04-007-S11 - R64: Support reads, read only"""
        s, repo = service([entry(1)])
        assert len(asyncio.run(s.read(who(10002), {}))["items"]) == 1 and len(repo.asked) == 1

    @pytest.mark.parametrize("role", [20001, 20002, None, "x"])
    def test_only_platform_people_read(self, role):
        """@tc TC-PLT04-007-S10"""
        s, repo = service([entry(1)])
        with pytest.raises(ForbiddenException):
            asyncio.run(s.read(who(role), {}))
        assert repo.asked == []

    def test_shorten_keeps_non_addresses(self):
        """@tc TC-PLT04-007-J14"""
        assert shorten(None) is None and shorten("tenant-9") == "tenant-9" and shorten("a@b.example") == "a***@b.example"
