"""
@file     libs/usage/services/test_usage_query_service.py
@module   Tenant usage
@description  Tests of the IST day rules and of the usage report and CSV.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN08-001, US-TEN08-002
@subtask  ST-TEN08-001-BE-04
"""
import asyncio
import uuid
from datetime import UTC, date, datetime

import pytest

from libs.cache import RateLimitedException
from libs.common import FakeClock, ForbiddenException, InvalidRequestException, Principal, RoleCode
from libs.usage import IstDayService, UsageQueryService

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
    def __init__(self, allowance=300000, totals=(0, 0), rows=None):
        self._a, self._t, self._r = allowance, totals, rows or {}
        self.asked = []

    def __call__(self, session):
        return self

    async def allowance(self, tenant):
        self.asked.append(tenant)
        return self._a

    async def month_totals(self, tenant, month):
        return self._t

    async def days(self, tenant, first, last):
        return {d: v for d, v in self._r.items() if first <= d <= last}


def actor(role=RoleCode.TENANT_ADMIN, tenant=TENANT):
    return Principal(kind="user", subject_id="u-1", tenant_id=tenant, role=role)


def make(read=None, now=NOW):
    audits = []

    async def audit(a, tenant, event, details):
        audits.append((tenant, event, details))

    clock = FakeClock(now)
    return UsageQueryService(FakeUnit(), read or FakeRead(), audit, clock), audits, clock


def run(coro):
    return asyncio.run(coro)


class TestIstDayService:
    def test_a_moment_late_in_the_utc_day_is_already_the_next_ist_day(self):
        """@tc TC-TEN08-001-P01"""
        assert IstDayService.day_of(datetime(2026, 12, 7, 18, 29, tzinfo=UTC)) == date(2026, 12, 7)
        assert IstDayService.day_of(datetime(2026, 12, 7, 18, 30, tzinfo=UTC)) == date(2026, 12, 8)

    def test_month_start_and_end_including_december_and_leap_february(self):
        """@tc TC-TEN08-001-P02"""
        assert IstDayService.month_start(date(2026, 12, 8)) == date(2026, 12, 1)
        assert IstDayService.month_end(date(2026, 12, 8)) == date(2026, 12, 31)
        assert IstDayService.month_end(date(2028, 2, 3)) == date(2028, 2, 29)


class TestReport:
    def test_the_default_month_is_this_ist_month_with_zeros_for_quiet_days_newest_first(self):
        """@tc TC-TEN08-001-P03"""
        svc, _, _ = make(FakeRead(300000, (186400, 190000), {date(2026, 12, 8): (500, 520), date(2026, 12, 6): (7, 9)}))
        r = run(svc.report(actor()))
        assert r["month"] == "2026-12" and r["checks_used"] == 186400 and r["share_percent"] == 62
        assert [d["day"] for d in r["days"]] == ["2026-12-08", "2026-12-07", "2026-12-06", "2026-12-05", "2026-12-04", "2026-12-03", "2026-12-02", "2026-12-01"]
        assert r["days"][0] == {"day": "2026-12-08", "checks": 500, "photos": 520} and r["days"][1]["checks"] == 0
        assert not r["warning_80"] and not r["limit_reached"] and not r["empty"]

    def test_eighty_percent_warns_and_the_allowance_stops_the_meter(self):
        """@tc TC-TEN08-001-P04"""
        r = run(make(FakeRead(100, (80, 80)))[0].report(actor()))
        assert r["warning_80"] and not r["limit_reached"]
        r = run(make(FakeRead(100, (100, 100)))[0].report(actor()))
        assert r["limit_reached"] and r["share_percent"] == 100
        r = run(make(FakeRead(100, (79, 79)))[0].report(actor()))
        assert not r["warning_80"]

    def test_no_rows_at_all_is_empty(self):
        """@tc TC-TEN08-001-P05"""
        svc, _, _ = make(FakeRead(300000, None))
        r = run(svc.report(actor()))
        assert r["empty"] and r["checks_used"] == 0

    def test_a_past_month_lists_all_its_days(self):
        """@tc TC-TEN08-001-P06"""
        r = run(make()[0].report(actor(), "2026-11"))
        assert len(r["days"]) == 30 and r["days"][0]["day"] == "2026-11-30"

    def test_the_tenant_is_the_sessions_and_a_viewer_may_read(self):
        """@tc TC-TEN08-001-S01"""
        read = FakeRead()
        svc, _, _ = make(read)
        run(svc.report(actor(RoleCode.VIEWER)))
        assert [str(t) for t in read.asked] == [TENANT]

    @pytest.mark.parametrize("who", [actor(RoleCode.PLATFORM_SUPER_ADMIN), actor(RoleCode.PLATFORM_SUPPORT), actor(tenant=None)])
    def test_a_platform_person_or_a_session_without_a_tenant_is_refused(self, who):
        """@tc TC-TEN08-001-S02"""
        read = FakeRead()
        with pytest.raises(ForbiddenException):
            run(make(read)[0].report(who))
        assert read.asked == []

    @pytest.mark.parametrize("month", ["2026-13", "2026-1", "abc", "2027-01", "2026-12-01", "2026-08", 5, "２０２６-１１"])
    def test_a_bad_future_or_too_old_month_is_400_and_nothing_is_read(self, month):
        """@tc TC-TEN08-001-E01"""
        read = FakeRead()
        with pytest.raises(InvalidRequestException):
            run(make(read)[0].report(actor(), month))
        assert read.asked == []


class TestExport:
    def test_the_csv_has_the_same_days_and_totals_as_the_page_and_is_audited(self):
        """@tc TC-TEN08-002-P01"""
        rows = {date(2026, 12, 8): (500, 520), date(2026, 12, 6): (7, 9)}
        svc, audits, _ = make(FakeRead(300000, (507, 529), rows))
        text = run(svc.export_csv(actor(), "2026-12-01", "2026-12-08"))
        page = run(svc.report(actor()))
        lines = text.split("\r\n")
        assert lines[0] == "day,checks,photos" and lines[-1] == "" and len(lines) == 10
        assert lines[1:-1] == [f"{d['day']},{d['checks']},{d['photos']}" for d in page["days"]]
        assert audits == [(uuid.UUID(TENANT), "usage_exported", {"from": "2026-12-01", "to": "2026-12-08"})]

    @pytest.mark.parametrize("a,b", [("2026-12-08", "2026-12-01"), ("2026-12-01", "2026-12-09"), ("2026-02-01", "2026-02-10"), ("2026-12-1", "2026-12-08"), (None, "2026-12-08"), ("2026-02-30", "2026-12-08")])
    def test_a_bad_period_is_400_with_no_audit(self, a, b):
        """@tc TC-TEN08-002-E01"""
        svc, audits, _ = make()
        with pytest.raises(InvalidRequestException):
            run(svc.export_csv(actor(), a, b))
        assert audits == []

    def test_the_oldest_kept_day_is_allowed_and_one_day_older_is_400(self):
        """@tc TC-TEN08-002-E02"""
        svc, _, _ = make()
        assert len(run(svc.export_csv(actor(), "2026-09-07", "2026-12-08")).splitlines()) == 94
        with pytest.raises(InvalidRequestException):
            run(svc.export_csv(actor(), "2026-09-06", "2026-12-08"))

    def test_a_platform_person_is_refused_and_ten_a_minute_is_the_limit_per_person(self):
        """@tc TC-TEN08-002-S01"""
        svc, _, clock = make()
        with pytest.raises(ForbiddenException):
            run(svc.export_csv(actor(RoleCode.PLATFORM_SUPPORT), "2026-12-01", "2026-12-08"))
        for _ in range(10):
            run(svc.export_csv(actor(), "2026-12-01", "2026-12-08"))
        with pytest.raises(RateLimitedException):
            run(svc.export_csv(actor(), "2026-12-01", "2026-12-08"))
        clock.advance(minutes=1)
        run(svc.export_csv(actor(), "2026-12-01", "2026-12-08"))
