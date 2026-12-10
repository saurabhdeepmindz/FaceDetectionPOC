"""
@file     libs/telemetry/services/test_report_service.py
@module   Reports
@description  Tests of the CSV reports: types, period, roles, gate, rate limit, audit and safe cells.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-001
@subtask  ST-API06-001-BE-03
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

from libs.cache import RateLimitedException
from libs.common import FakeClock, ForbiddenException, InvalidRequestException, Principal, RoleCode
from libs.telemetry import ReportService
from libs.telemetry.services.test_dashboard_service import FakeRead, FakeUnit

TENANT = str(uuid.uuid4())
NOW = datetime(2026, 12, 8, 10, tzinfo=UTC)


def actor(role=RoleCode.TENANT_ADMIN, tenant=TENANT):
    return Principal(kind="user", subject_id="u-1", tenant_id=tenant, role=role)


def make(read=None):
    audited = []

    async def audit(who, tenant, event, details):
        audited.append((event, details))

    return ReportService(FakeUnit(), read or FakeRead(), audit, FakeClock(NOW)), audited


def run(c):
    return asyncio.run(c)


class TestReports:
    def test_checks_by_day_is_a_csv_with_a_bom_period_line_and_rows(self):
        """@tc TC-API06-001-P01"""
        svc, audited = make()
        text, name = run(svc.build(actor(), {"type": "checks_by_day", "from": "2026-12-01", "to": "2026-12-08"}))
        lines = text.lstrip("\ufeff").split("\r\n")
        assert text.startswith("\ufeff") and lines[0].startswith("Period,2026-12-01 to 2026-12-08") and lines[1] == "Day (IST),Checks,Average ms,p95 ms"
        assert lines[2].startswith("2026-12-08,12,110,200") and name == "report-checks_by_day-2026-12-01-2026-12-08.csv"
        assert audited[0][0] == "report_downloaded" and audited[0][1]["rows"] == 2

    def test_refusals_by_reason_and_summary(self):
        """@tc TC-API06-001-P02"""
        svc, _ = make()
        text, _ = run(svc.build(actor(), {"type": "refusals_by_reason"}))
        assert "SPOOF_SUSPECTED,3,30" in text
        text, _ = run(svc.build(actor(), {"type": "summary"}))
        assert "Matched,60" in text and "All checks,100" in text and "p95 ms,180" in text

    def test_the_gate_choice_lists_the_tenants_groups_for_the_administrator_only(self):
        """@tc TC-API06-001-P03"""
        svc, _ = make()
        assert run(svc.gates(actor())) == [{"id": "grp_aaa", "name": "Main gate"}, {"id": "grp_bbb", "name": "Back gate"}]
        with pytest.raises(ForbiddenException):
            run(svc.gates(actor(RoleCode.VIEWER)))

    def test_a_period_over_31_days_or_bad_input_is_400_and_reads_nothing(self):
        """@tc TC-API06-001-S01"""
        svc, audited = make()
        for q in ({"type": "nope"}, {"type": "summary", "from": "2026-10-01", "to": "2026-12-08"}, {"type": "summary", "from": "x"}, {"type": "summary", "to": "2027-01-01"}, {"type": "summary", "gate": "a b"}, {"type": "summary", "from": "2026-12-08", "to": "2026-12-01"}):
            with pytest.raises(InvalidRequestException):
                run(svc.build(actor(), q))
        assert audited == [] and svc._unit.scopes == []

    def test_only_the_tenant_administrator_may_ask(self):
        """@tc TC-API06-001-S02"""
        svc, _ = make()
        for who in (actor(RoleCode.VIEWER), actor(RoleCode.PLATFORM_SUPER_ADMIN, None), actor(tenant="bad")):
            with pytest.raises(ForbiddenException):
                run(svc.build(who, {"type": "summary"}))

    def test_an_unknown_gate_is_refused_and_a_known_gate_is_named(self):
        """@tc TC-API06-001-S03"""
        svc, _ = make()
        with pytest.raises(InvalidRequestException):
            run(svc.build(actor(), {"type": "summary", "gate": "grp_zzz"}))
        text, _ = run(svc.build(actor(), {"type": "summary", "gate": "grp_aaa"}))
        assert "Gate,grp_aaa" in text

    def test_the_seventh_report_in_a_minute_is_rate_limited(self):
        """@tc TC-API06-001-S04"""
        svc, _ = make()
        for _ in range(6):
            run(svc.build(actor(), {"type": "summary"}))
        with pytest.raises(RateLimitedException):
            run(svc.build(actor(), {"type": "summary"}))

    def test_a_cell_that_looks_like_a_formula_is_made_safe(self):
        """@tc TC-API06-001-S05"""
        from libs.telemetry import ReasonCount
        svc, _ = make(FakeRead(reasons=[ReasonCount("=CMD()", 1)]))
        text, _ = run(svc.build(actor(), {"type": "refusals_by_reason"}))
        assert "\r\n=CMD" not in text
