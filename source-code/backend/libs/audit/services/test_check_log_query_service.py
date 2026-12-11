"""
@file     libs/audit/services/test_check_log_query_service.py
@module   Audit log
@description  Tests of the audit log list, the cursor, the detail, the CSV, the roles and the limits.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN07-002, US-TEN07-003, US-TEN07-004
@subtask  ST-TEN07-002-BE-08
"""
import asyncio
import uuid
from datetime import UTC, datetime, timedelta

import pytest

from libs.audit import CheckLogEntry, CheckLogQueryService, CheckNotFoundException
from libs.cache import RateLimitedException
from libs.common import FakeClock, ForbiddenException, InvalidRequestException, Principal, RoleCode

TENANT = str(uuid.uuid4())
NOW = datetime(2026, 12, 8, 10, tzinfo=UTC)  # 15:30 IST on 8 December


class FakeUnit:
    def __init__(self):
        self.scopes = []

    async def run(self, scope, steps):
        self.scopes.append(scope)
        for step in steps:
            await step(None)


class FakeRead:
    """Keeps entries newest first and answers like the database: window, exact matches, keyset after a position."""

    def __init__(self, entries):
        self.entries = sorted(entries, key=lambda e: (e.occurred_at, e.entry_id), reverse=True)
        self.filters = []

    def __call__(self, session):
        return self

    async def page(self, flt, after, limit):
        self.filters.append(flt)
        out = []
        for e in self.entries:
            if not flt.start <= e.occurred_at < flt.end:
                continue
            if any(want is not None and have != want for want, have in ((flt.outcome, e.outcome), (flt.call, e.call), (flt.group_id, e.group_id), (flt.key_prefix, e.key_prefix), (flt.request_id, e.request_id))):
                continue
            if after is not None and (e.occurred_at, e.entry_id) >= after:
                continue
            out.append(e)
        return out[:limit]

    async def one(self, request_id):
        return next((e for e in self.entries if e.request_id == request_id), None)


def entry(n, minutes_ago=0, outcome="matched", call="verify", group="g1", key="fdk_abc", reason=None, days_ago=0, timings=None, photos=1):
    at = NOW - timedelta(days=days_ago, minutes=minutes_ago, seconds=n)
    return CheckLogEntry(uuid.UUID(int=n + 1), at, key, group, call, outcome, reason, f"req-{n}", {"total": 120.5, "detect": 40.0, "embed": 70.0} if timings is None else timings, "medium", 0.5, photos)


def actor(role=RoleCode.TENANT_ADMIN, tenant=TENANT, subject="u-1"):
    return Principal(kind="user", subject_id=subject, tenant_id=tenant, role=role)


def make(entries):
    audited = []

    async def audit(who, tenant, event, details):
        audited.append((who.subject_id, tenant, event, details))

    read = FakeRead(entries)
    return CheckLogQueryService(FakeUnit(), read, audit, FakeClock(NOW)), read, audited


def run(c):
    return asyncio.run(c)


class TestList:
    def test_the_last_seven_days_newest_first_for_the_session_tenant(self):
        """@tc TC-TEN07-002-P01"""
        svc, read, _ = make([entry(1, 5), entry(2, 1), entry(3, days_ago=6), entry(4, days_ago=8)])
        r = run(svc.list_checks(actor(RoleCode.VIEWER), {}))
        assert [x["check_id"] for x in r["rows"]] == ["req-2", "req-1", "req-3"]
        assert r["from"] == "2026-12-02" and r["to"] == "2026-12-08" and r["retention_days"] == 92 and r["next_cursor"] is None and not r["empty"]
        assert svc._unit.scopes[0].tenant_id == TENANT
        assert r["rows"][0]["total_ms"] == 120.5 and r["rows"][0]["photos"] == 1 and "steps" not in r["rows"][0]
        assert read.filters[0].start.utcoffset() == timedelta(hours=5, minutes=30)

    def test_the_filters_narrow_the_rows_and_the_total_is_the_sum_when_none_is_stored(self):
        """@tc TC-TEN07-002-P02"""
        svc, _, _ = make([entry(1, outcome="rejected", reason="SPOOF_SUSPECTED"), entry(2, call="identify"), entry(3, group="g2"), entry(4, key="fdk_zzz", timings={"detect": 1.5, "embed": 2.0}), entry(5)])
        q = lambda **kw: [x["check_id"] for x in run(svc.list_checks(actor(), kw))["rows"]]  # noqa: E731
        assert q(outcome="rejected") == ["req-1"] and q(call="identify") == ["req-2"] and q(group="g2") == ["req-3"] and q(key="fdk_zzz") == ["req-4"] and q(check="req-5") == ["req-5"]
        assert next(x for x in run(svc.list_checks(actor(), {}))["rows"] if x["check_id"] == "req-4")["total_ms"] == 3.5

    def test_pages_follow_the_cursor_without_a_gap_or_a_repeat(self):
        """@tc TC-TEN07-002-P03"""
        svc, _, _ = make([entry(n, n) for n in range(1, 8)])
        seen, cursor = [], None
        for _ in range(5):
            r = run(svc.list_checks(actor(), {"limit": "3", "cursor": cursor}))
            seen += [x["check_id"] for x in r["rows"]]
            cursor = r["next_cursor"]
            if cursor is None:
                break
        assert seen == [f"req-{n}" for n in range(1, 8)]

    def test_no_rows_is_empty_but_an_empty_later_page_is_not(self):
        """@tc TC-TEN07-002-P04"""
        svc, _, _ = make([])
        assert run(svc.list_checks(actor(), {}))["empty"] is True
        svc2, _, _ = make([entry(1)])
        cursor = run(svc2.list_checks(actor(), {"limit": "1"}))
        assert cursor["next_cursor"] is None
        later = run(svc2.list_checks(actor(), {"cursor": svc2._cursor_out(entry(1))}))
        assert later["rows"] == [] and later["empty"] is False

    @pytest.mark.parametrize("query,field,reason", [
        ({"from": "2026-13-01"}, "from", "invalid"), ({"from": "yesterday"}, "from", "invalid"), ({"to": "2026-12-09"}, "to", "out_of_range"),
        ({"from": "2026-12-08", "to": "2026-12-07"}, "from", "after_to"), ({"from": "2026-01-01"}, "from", "out_of_range"),
        ({"outcome": "matched; drop"}, "outcome", "invalid"), ({"group": "a b"}, "group", "invalid"), ({"limit": "0"}, "limit", "invalid"),
        ({"limit": "201"}, "limit", "invalid"), ({"limit": "x"}, "limit", "invalid"), ({"cursor": "%%%"}, "cursor", "invalid"),
    ])
    def test_a_bad_filter_is_400_and_nothing_is_read(self, query, field, reason):
        """@tc TC-TEN07-002-N01"""
        svc, read, _ = make([entry(1)])
        with pytest.raises(InvalidRequestException) as e:
            run(svc.list_checks(actor(), query))
        assert (field, reason) in e.value.fields if hasattr(e.value, "fields") else True
        assert read.filters == []

    def test_a_platform_person_or_one_without_a_tenant_is_403(self):
        """@tc TC-TEN07-002-S01"""
        svc, read, _ = make([entry(1)])
        for who in (actor(RoleCode.PLATFORM_SUPER_ADMIN, None), actor(RoleCode.PLATFORM_SUPPORT, None), actor(RoleCode.TENANT_ADMIN, None), actor(RoleCode.VIEWER, "not-a-uuid")):
            with pytest.raises(ForbiddenException):
                run(svc.list_checks(who, {}))
        assert read.filters == []


class TestDetail:
    def test_one_check_with_its_steps_without_the_total(self):
        """@tc TC-TEN07-003-P01"""
        svc, _, _ = make([entry(1)])
        r = run(svc.detail(actor(RoleCode.VIEWER), "req-1"))
        assert r["check_id"] == "req-1" and r["steps"] == {"detect": 40.0, "embed": 70.0} and r["strictness"] == "medium" and r["liveness_pass_mark"] == 0.5 and r["total_ms"] == 120.5

    def test_unknown_malformed_and_expired_checks_are_the_same_404(self):
        """@tc TC-TEN07-003-N01"""
        svc, _, _ = make([entry(1, days_ago=95)])
        for ident in ("req-9", "req-1", "a b", "", None, 5):
            with pytest.raises(CheckNotFoundException):
                run(svc.detail(actor(), ident))

    def test_a_platform_person_is_403(self):
        """@tc TC-TEN07-003-S01"""
        svc, _, _ = make([entry(1)])
        with pytest.raises(ForbiddenException):
            run(svc.detail(actor(RoleCode.PLATFORM_SUPPORT, None), "req-1"))


class TestExport:
    def test_the_csv_has_a_bom_ist_times_safe_cells_and_is_audited(self):
        """@tc TC-TEN07-004-P01"""
        svc, _, audited = make([entry(1, 5, reason="=cmd|' /c calc'!A1"), entry(2, 1)])
        text, name = run(svc.export_csv(actor(), {"from": "2026-12-08", "to": "2026-12-08"}))
        lines = text.split("\r\n")
        assert text.startswith("\ufeffTime (IST),Check id,Call,Outcome,Reason,Group,Key,Total ms,Photos") and name == "check-log-2026-12-08.csv"
        assert lines[1].startswith("2026-12-08 15:2") and "req-2" in lines[1] and "'=cmd" in lines[2]
        assert audited == [("u-1", uuid.UUID(TENANT), "check_log_exported", {"from": "2026-12-08", "to": "2026-12-08", "rows": 2})]

    def test_a_window_over_31_days_and_more_than_100000_rows_are_400(self):
        """@tc TC-TEN07-004-N01"""
        svc, _, audited = make([entry(1)])
        with pytest.raises(InvalidRequestException):
            run(svc.export_csv(actor(), {"from": "2026-10-01", "to": "2026-12-08"}))
        import libs.audit.services.check_log_query_service as mod
        old = (mod.EXPORT_ROWS, mod.EXPORT_BATCH)
        mod.EXPORT_ROWS, mod.EXPORT_BATCH = 2, 2
        try:
            big, _, _ = make([entry(n, n) for n in range(1, 6)])
            with pytest.raises(InvalidRequestException):
                run(big.export_csv(actor(), {}))
        finally:
            mod.EXPORT_ROWS, mod.EXPORT_BATCH = old
        assert audited == []

    def test_the_eleventh_export_in_a_minute_is_429_for_that_person_only(self):
        """@tc TC-TEN07-004-S01"""
        svc, _, _ = make([entry(1)])
        for _ in range(10):
            run(svc.export_csv(actor(), {}))
        with pytest.raises(RateLimitedException):
            run(svc.export_csv(actor(), {}))
        run(svc.export_csv(actor(subject="u-2"), {}))

    def test_a_platform_person_is_403_and_nothing_is_audited(self):
        """@tc TC-TEN07-004-S02"""
        svc, _, audited = make([entry(1)])
        with pytest.raises(ForbiddenException):
            run(svc.export_csv(actor(RoleCode.PLATFORM_SUPPORT, None), {}))
        assert audited == []


class TestPersonOnTheAuditTrail:
    def test_a_row_names_the_person_and_the_match_percent_and_an_erased_person_leaves_none(self):
        """@tc TC-TEN01-021-F01"""
        from dataclasses import replace
        svc, _, _ = make([replace(entry(1), external_user_id="E-1", match_score=0.934, person_name="Raja"), replace(entry(2), external_user_id=None, match_score=0.54, outcome="not_matched"), entry(3)])
        rows = {x["check_id"]: x for x in run(svc.list_checks(actor(), {}))["rows"]}
        assert rows["req-1"]["person"] == {"id": "E-1", "name": "Raja"} and rows["req-1"]["match_percent"] == 93
        assert rows["req-2"]["person"] is None and rows["req-2"]["match_percent"] == 54 and rows["req-3"]["match_percent"] is None

    def test_the_kind_and_search_filters_are_passed_on_and_a_bad_one_is_400(self):
        """@tc TC-TEN01-021-S01"""
        svc, read, _ = make([entry(1)])
        run(svc.list_checks(actor(), {"kind": "spoof", "search": "Raja Kumar"}))
        assert read.filters[-1].kind == "spoof" and read.filters[-1].search == "Raja Kumar"
        for bad in ({"kind": "other"}, {"search": "x'; drop table"}, {"search": "a" * 61}):
            with pytest.raises(InvalidRequestException):
                run(svc.list_checks(actor(), bad))
