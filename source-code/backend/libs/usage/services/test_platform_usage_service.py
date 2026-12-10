"""
@file     libs/usage/services/test_platform_usage_service.py
@module   Platform usage
@description  Tests of the platform usage report, its CSV and the CSV-safe cells.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-003, US-PLT03-004
@subtask  ST-PLT03-003-BE-13
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

from libs.cache import RateLimitedException
from libs.common import FakeClock, ForbiddenException, InvalidRequestException, Principal, RoleCode
from libs.usage import CsvSafeTextService, MonthSums, PlatformUsageService, TenantEntry
from libs.usage.services.test_usage_query_service import FakeUnit

A, B = uuid.uuid4(), uuid.uuid4()
NOW = datetime(2026, 12, 8, 10, tzinfo=UTC)


class FakeRead:
    def __init__(self, names=("Alpha Industries", "Beta Co"), sums=None):
        self.entries = [TenantEntry(A, names[0], "ALPHA", "active"), TenantEntry(B, names[1], "BETA", "suspended")]
        self.sums_by = sums if sums is not None else {A: MonthSums(10, 6, 4, 2, 1, 12)}
        self.asked = []

    def __call__(self, session):
        return self

    async def tenants(self):
        return self.entries

    async def sums(self, first, last):
        self.asked.append((first, last))
        return self.sums_by


def actor(role=RoleCode.PLATFORM_SUPPORT):
    return Principal(kind="user", subject_id="p-1", tenant_id=None, role=role)


def make(read=None):
    audits = []

    async def audit(a, event, details):
        audits.append((event, details))

    clock = FakeClock(NOW)
    return PlatformUsageService(FakeUnit(), read or FakeRead(), audit, clock), audits, clock


def run(c):
    return asyncio.run(c)


class TestReport:
    def test_the_default_is_this_month_with_a_row_for_every_tenant_and_a_total(self):
        """@tc TC-PLT03-003-P01"""
        read = FakeRead()
        r = run(make(read)[0].report(actor()))
        assert (r["from"], r["to"], r["current_month"], r["oldest_month"]) == ("2026-12", "2026-12", "2026-12", "2025-01")
        assert [x["code"] for x in r["rows"]] == ["ALPHA", "BETA"] and r["rows"][1]["checks"] == 0 and r["rows"][1]["status"] == "suspended"
        assert r["total"] == {"checks": 10, "matched": 6, "not_matched": 4, "refused": 2, "spoof": 1, "photos": 12}
        assert r["sums_agree"] and not r["empty"] and len(r["tenant_options"]) == 2
        assert [(a.isoformat(), b.isoformat()) for a, b in read.asked] == [("2026-12-01", "2026-12-01")]

    def test_one_tenant_and_a_period_of_several_months(self):
        """@tc TC-PLT03-003-P02"""
        r = run(make()[0].report(actor(RoleCode.PLATFORM_SUPER_ADMIN), "2026-10", "2026-12", str(B)))
        assert [x["code"] for x in r["rows"]] == ["BETA"] and r["empty"] and r["total"]["checks"] == 0

    def test_a_period_whose_outcomes_do_not_add_up_is_flagged(self):
        """@tc TC-PLT03-003-N01"""
        r = run(make(FakeRead(sums={A: MonthSums(10, 6, 3, 0, 0, 0)}))[0].report(actor()))
        assert r["sums_agree"] is False

    @pytest.mark.parametrize("role", [RoleCode.TENANT_ADMIN, RoleCode.VIEWER, None])
    def test_a_tenant_person_is_refused_and_nothing_is_read(self, role):
        """@tc TC-PLT03-003-S01"""
        read = FakeRead()
        with pytest.raises(ForbiddenException):
            run(make(read)[0].report(actor(role)))
        assert read.asked == []

    @pytest.mark.parametrize("a,b,t", [("2026-13", None, None), ("2026-1", None, None), (5, None, None), ("2026-12", "2026-11", None), ("2026-12", "2027-01", None),
                                       ("2024-12", "2026-12", None), ("2024-11", "2024-12", None), (None, None, "not-a-uuid"), (None, None, str(uuid.uuid4())), (None, None, 7)])
    def test_a_bad_month_period_or_tenant_is_400(self, a, b, t):
        """@tc TC-PLT03-003-E01"""
        with pytest.raises(InvalidRequestException):
            run(make()[0].report(actor(), a, b, t))

    def test_the_longest_period_is_24_months(self):
        """@tc TC-PLT03-003-E02"""
        assert run(make()[0].report(actor(), "2025-01", "2026-12"))["from"] == "2025-01"


class TestExport:
    def test_the_csv_has_a_bom_a_header_a_row_each_and_a_total_and_is_audited(self):
        """@tc TC-PLT03-004-P01"""
        svc, audits, _ = make()
        text, name = run(svc.export_csv(actor()))
        lines = text.split("\r\n")
        assert text.startswith("\ufeffTenant,Code,Status,Checks") and name == "platform-usage-2026-12.csv"
        assert lines[1] == "Alpha Industries,ALPHA,active,10,6,4,2,1,12" and lines[3] == "All tenants,,,10,6,4,2,1,12" and lines[-1] == ""
        assert audits == [("platform_usage_exported", {"from": "2026-12", "to": "2026-12", "tenant": None})]

    def test_a_period_is_in_the_file_name_and_a_formula_in_a_tenant_name_is_made_plain_text(self):
        """@tc TC-PLT03-004-S01"""
        svc, _, _ = make(FakeRead(names=("=HYPERLINK(\"x\")", "Beta, Co")))
        text, name = run(svc.export_csv(actor(), "2026-10", "2026-12"))
        assert name == "platform-usage-2026-10-2026-12.csv"
        assert "'=HYPERLINK" in text and '"Beta, Co"' in text and "\n=HYPERLINK" not in text

    def test_a_tenant_person_gets_nothing_and_no_audit(self):
        """@tc TC-PLT03-004-S02"""
        svc, audits, _ = make()
        with pytest.raises(ForbiddenException):
            run(svc.export_csv(actor(RoleCode.TENANT_ADMIN)))
        assert audits == []

    def test_ten_exports_a_minute_for_each_person(self):
        """@tc TC-PLT03-004-S03"""
        svc, _, clock = make()
        for _ in range(10):
            run(svc.export_csv(actor()))
        with pytest.raises(RateLimitedException):
            run(svc.export_csv(actor()))
        run(svc.export_csv(Principal(kind="user", subject_id="p-2", tenant_id=None, role=RoleCode.PLATFORM_SUPPORT)))
        clock.advance(minutes=1)
        run(svc.export_csv(actor()))


class TestCsvSafeText:
    @pytest.mark.parametrize("raw,safe", [("=1+1", "'=1+1"), ("+x", "'+x"), ("-x", "'-x"), ("@x", "'@x"), ("a,b", '"a,b"'), ('a"b', '"a""b"'), ("plain", "plain"), (5, "5")])
    def test_safe_cell(self, raw, safe):
        """@tc TC-PLT03-004-S04"""
        assert CsvSafeTextService.safe_cell(raw) == safe
