"""
@file     libs/usage/services/test_platform_overview_service.py
@module   Platform overview
@description  Tests of the platform overview figures and of their agreement with the usage report.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-005, US-PLT03-013
@subtask  ST-PLT03-005-BE-07
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

from libs.common import FakeClock, ForbiddenException, Principal, RoleCode
from libs.usage import MonthSums, OverviewRow, PlatformOverviewService, PlatformUsageService, TenantEntry
from libs.usage.services.test_usage_query_service import FakeUnit

NOW = datetime(2026, 12, 8, 10, tzinfo=UTC)


def row(name, checks, allowance=None, status="active"):
    return OverviewRow(uuid.uuid4(), name, name[:3].upper(), status, checks, allowance)


class FakeRead:
    def __init__(self, rows):
        self.rows, self.asked = rows, []

    def __call__(self, session):
        return self

    async def overview_rows(self, month):
        self.asked.append(month)
        return self.rows

    async def tenants(self):
        return [TenantEntry(r.tenant_id, r.name, r.code, r.status) for r in self.rows]

    async def sums(self, first, last):
        return {r.tenant_id: MonthSums(r.checks, r.checks, 0, 0, 0, r.checks) for r in self.rows}


def actor(role=RoleCode.PLATFORM_SUPPORT):
    return Principal(kind="user", subject_id="p-1", tenant_id=None, role=role)


def make(rows):
    return PlatformOverviewService(FakeUnit(), FakeRead(rows), FakeClock(NOW))


def run(c):
    return asyncio.run(c)


class TestOverview:
    def test_counts_by_state_the_checks_of_this_month_and_the_busiest_with_their_share(self):
        """@tc TC-PLT03-005-P01"""
        rows = [row("Alpha", 600), row("Beta", 300, status="suspended"), row("Gamma", 100), row("Delta", 0), row("Old", 0, status="offboarded")]
        svc = make(rows)
        r = run(svc.build(actor()))
        assert r["month"] == "2026-12" and r["counts"] == {"active": 3, "suspended": 1, "offboarded": 1} and r["total_tenants"] == 5
        assert r["checks_this_month"] == 1000 and not r["empty"]
        assert [(b["name"], b["checks"], b["share_percent"]) for b in r["busiest"]] == [("Alpha", 600, 60), ("Beta", 300, 30), ("Gamma", 100, 10)]
        assert svc._read.asked[0].isoformat() == "2026-12-01"

    def test_only_the_five_busiest_are_listed_and_a_tenant_with_no_checks_is_left_out(self):
        """@tc TC-PLT03-005-P02"""
        r = run(make([row(f"T{n}", n) for n in range(0, 9)]).build(actor()))
        assert [b["checks"] for b in r["busiest"]] == [8, 7, 6, 5, 4]

    def test_close_to_the_allowance_from_eighty_per_cent_highest_first_and_only_active_tenants_with_an_allowance(self):
        """@tc TC-PLT03-005-P03"""
        rows = [row("Low", 79, 100), row("Edge", 80, 100), row("Full", 150, 100), row("None", 900, None), row("Zero", 5, 0), row("Quiet", 90, 100, "suspended")]
        r = run(make(rows).build(actor(RoleCode.PLATFORM_SUPER_ADMIN)))
        assert [(n["name"], n["percent"]) for n in r["near_allowance"]] == [("Full", 150), ("Edge", 80)]

    def test_no_tenants_is_the_empty_state(self):
        """@tc TC-PLT03-007-P01"""
        r = run(make([]).build(actor()))
        assert r["empty"] and r["counts"] == {"active": 0, "suspended": 0, "offboarded": 0} and r["busiest"] == [] and r["checks_this_month"] == 0

    @pytest.mark.parametrize("role", [RoleCode.TENANT_ADMIN, RoleCode.VIEWER, None])
    def test_a_tenant_person_is_refused_and_nothing_is_read(self, role):
        """@tc TC-PLT03-005-S01"""
        svc = make([row("Alpha", 1)])
        with pytest.raises(ForbiddenException):
            run(svc.build(actor(role)))
        assert svc._read.asked == []

    def test_the_overview_and_the_usage_report_agree_for_the_same_month(self):
        """@tc TC-PLT03-013-P01"""
        rows = [row("Alpha", 600), row("Beta", 300, status="suspended"), row("Gamma", 100)]
        overview = run(make(rows).build(actor()))
        read = FakeRead(rows)
        report = run(PlatformUsageService(FakeUnit(), read, _audit, FakeClock(NOW)).report(actor()))
        assert overview["checks_this_month"] == report["total"]["checks"]
        assert {b["name"]: b["checks"] for b in overview["busiest"]} == {r["name"]: r["checks"] for r in report["rows"] if r["checks"]}


async def _audit(*args):
    return None
