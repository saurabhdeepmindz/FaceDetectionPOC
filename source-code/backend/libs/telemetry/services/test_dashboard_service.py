"""
@file     libs/telemetry/services/test_dashboard_service.py
@module   Tenant dashboard
@description  Tests of the dashboard figures, series, CSV, roles and limits.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-003, US-TEN01-004, US-TEN01-005
@subtask  ST-TEN01-003-BE-15
"""
import asyncio
import uuid
from datetime import UTC, datetime

import pytest

from libs.cache import RateLimitedException
from libs.common import FakeClock, ForbiddenException, InvalidRequestException, Principal, RoleCode
from libs.telemetry import DashboardService, Extras, Figures, Gate, Point, ReasonCount, Series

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
    def __init__(self, figures=None, reasons=None, points=None, gates=None, has_data=True):
        self.f = figures or Figures(60, 30, 7, 3, 180.5, 120.0)
        self.r = reasons if reasons is not None else [ReasonCount("SPOOF_SUSPECTED", 3), ReasonCount("FACE_TOO_SMALL", 5), ReasonCount("NO_FACE", 2)]
        self.p = points if points is not None else [Point(datetime(2026, 12, 8, 14), 12, 110.0, 200.0), Point(datetime(2026, 12, 8, 15), 8, None, None)]
        self.g = gates if gates is not None else [Gate("grp_aaa", "Main gate"), Gate("grp_bbb", "Back gate")]
        self.h = has_data
        self.x = Extras([ReasonCount("SPOOF_SUSPECTED", 3)], datetime(2026, 12, 8, 14, 31), 9, 2)
        self.windows = []
        self.steps = []

    async def enrolled(self):
        return 42

    def __call__(self, session):
        return self

    async def figures(self, window):
        self.windows.append(window)
        return self.f

    async def reasons(self, window, limit):
        return self.r

    async def extras(self, window):
        return self.x

    async def series(self, window, step):
        self.steps.append(step)
        return Series(step, self.p)

    async def gates(self):
        return self.g

    async def has_data(self):
        return self.h


def actor(role=RoleCode.TENANT_ADMIN, tenant=TENANT, subject="u-1"):
    return Principal(kind="user", subject_id=subject, tenant_id=tenant, role=role)


def make(read=None, status="active", usage=(1000, 850)):
    audited = []

    async def status_of(tenant):
        return status

    async def usage_of(session, tenant):
        return usage

    async def audit(who, tenant, event, details):
        audited.append((who.subject_id, tenant, event, details))

    read = read or FakeRead()
    return DashboardService(FakeUnit(), read, status_of, usage_of, audit, FakeClock(NOW)), read, audited


def run(c):
    return asyncio.run(c)


class TestSummary:
    def test_the_tiles_count_checks_and_refusals_and_the_response_time_against_the_target(self):
        """@tc TC-TEN01-003-P01"""
        svc, read, _ = make()
        r = run(svc.summary(actor(RoleCode.VIEWER), {}))
        assert r["tiles"] == {"checks": 90, "spoofs_blocked": 3, "refused": 10, "refused_percent": 10, "latency_p95_ms": 180.5, "latency_avg_ms": 120.0, "target_ms": 250, "roaming_filtered": 0, "enrolled_profiles": 42}
        assert (r["from"], r["to"], r["gate"]) == ("2026-12-02", "2026-12-08", None)
        assert svc._unit.scopes[0].tenant_id == TENANT
        assert read.windows[0].start.utcoffset().total_seconds() == 19800

    def test_the_outcome_mix_and_the_reasons_carry_their_shares(self):
        """@tc TC-TEN01-003-P02"""
        r = run(make()[0].summary(actor(), {}))
        assert [(m["outcome"], m["count"], m["share_percent"]) for m in r["outcome_mix"]] == [("matched", 60, 60), ("not_matched", 30, 30), ("refused", 7, 7), ("spoof", 3, 3)]
        assert [(x["reason"], x["share_percent"]) for x in r["reasons"]] == [("SPOOF_SUSPECTED", 30), ("FACE_TOO_SMALL", 50), ("NO_FACE", 20)]

    def test_the_extra_panels_give_spoofs_by_reason_the_busiest_minute_and_server_errors(self):
        """@tc TC-TEN01-003-P10"""
        r = run(make()[0].summary(actor(), {}))
        assert r["extras"] == {"spoof_reasons": [{"reason": "SPOOF_SUSPECTED", "count": 3}], "busiest": {"at": "2026-12-08T14:31", "checks": 9}, "server_errors": 2}

    def test_no_call_means_no_busiest_minute(self):
        """@tc TC-TEN01-003-P11"""
        read = FakeRead(Figures(), [], [], [], False)
        read.x = Extras()
        r = run(make(read, usage=(None, 0))[0].summary(actor(), {}))
        assert r["extras"] == {"spoof_reasons": [], "busiest": None, "server_errors": 0}

    def test_the_allowance_state_gates_and_freshness_are_given(self):
        """@tc TC-TEN01-007-P01"""
        r = run(make(status="suspended")[0].summary(actor(), {}))
        assert r["allowance"] == {"limit": 1000, "used": 850, "percent": 85} and r["tenant_status"] == "suspended" and r["has_data"] is True
        assert r["gates"] == [{"id": "grp_aaa", "name": "Main gate"}, {"id": "grp_bbb", "name": "Back gate"}] and r["data_to"] == "2026-12-08T10:00:00+00:00"

    def test_nothing_counted_yet_and_no_allowance_set(self):
        """@tc TC-TEN01-014-P01"""
        r = run(make(FakeRead(Figures(), [], [], [], False), usage=(None, 0))[0].summary(actor(), {}))
        assert r["has_data"] is False and r["tiles"]["checks"] == 0 and r["tiles"]["refused_percent"] == 0 and r["tiles"]["latency_p95_ms"] is None
        assert r["allowance"] == {"limit": 0, "used": 0, "percent": 0} and all(m["share_percent"] == 0 for m in r["outcome_mix"])

    def test_a_gate_of_the_tenant_narrows_the_window_and_an_unknown_gate_is_400(self):
        """@tc TC-TEN01-003-P03"""
        svc, read, _ = make()
        assert run(svc.summary(actor(), {"gate": "grp_bbb"}))["gate"] == "grp_bbb" and read.windows[0].gate == "grp_bbb"
        with pytest.raises(InvalidRequestException):
            run(svc.summary(actor(), {"gate": "grp_zzz"}))

    @pytest.mark.parametrize("query", [{"from": "2026-13-01"}, {"from": "x"}, {"to": "2026-12-09"}, {"from": "2026-12-08", "to": "2026-12-07"}, {"from": "2026-01-01"}, {"gate": "a b"}, {"gate": "x" * 101}])
    def test_a_bad_filter_is_400_and_nothing_is_read(self, query):
        """@tc TC-TEN01-003-N01"""
        svc, read, _ = make()
        with pytest.raises(InvalidRequestException):
            run(svc.summary(actor(), query))
        assert read.windows == []

    def test_a_platform_person_and_one_without_a_tenant_are_403(self):
        """@tc TC-TEN01-018-S01"""
        svc, read, _ = make()
        for who in (actor(RoleCode.PLATFORM_SUPER_ADMIN, None), actor(RoleCode.PLATFORM_SUPPORT, None), actor(RoleCode.TENANT_ADMIN, None), actor(RoleCode.VIEWER, "x")):
            for call in (svc.summary(who, {}), svc.series(who, {}), svc.export_csv(who, {"metric": "outcome"})):
                with pytest.raises(ForbiddenException):
                    run(call)
        assert read.windows == []


class TestSeries:
    def test_hours_for_a_short_window_and_days_for_a_long_one_and_a_chosen_step(self):
        """@tc TC-TEN01-004-P01"""
        svc, read, _ = make()
        r = run(svc.series(actor(), {"from": "2026-12-07", "to": "2026-12-08"}))
        assert r["step"] == "hour" and r["target_ms"] == 250 and r["points"][0] == {"at": "2026-12-08T14:00", "checks": 12, "avg_ms": 110.0, "p95_ms": 200.0}
        run(svc.series(actor(), {}))
        run(svc.series(actor(), {"step": "hour"}))
        assert read.steps == ["hour", "day", "hour"]
        with pytest.raises(InvalidRequestException):
            run(svc.series(actor(), {"step": "minute"}))


class TestExport:
    def test_each_panel_has_its_csv_with_a_bom_and_is_audited(self):
        """@tc TC-TEN01-005-P01"""
        svc, _, audited = make()
        text, name = run(svc.export_csv(actor(), {"metric": "outcome", "from": "2026-12-08", "to": "2026-12-08"}))
        assert text.startswith("\ufeffOutcome,Count,Share %\r\nmatched,60,60\r\n") and name == "dashboard-outcome-2026-12-08.csv"
        assert "Reason code,Count,Share %\r\nSPOOF_SUSPECTED,3,30" in run(svc.export_csv(actor(), {"metric": "reason"}))[0]
        assert "Time (IST),Checks\r\n2026-12-08 14:00,12\r\n" in run(svc.export_csv(actor(), {"metric": "checks"}))[0]
        latency = run(svc.export_csv(actor(), {"metric": "latency"}))[0]
        assert "Time (IST),Average ms,p95 ms\r\n2026-12-08 14:00,110.0,200.0\r\n2026-12-08 15:00,," in latency
        assert [a[2] for a in audited] == ["dashboard_exported"] * 4 and audited[0][3] == {"metric": "outcome", "from": "2026-12-08", "to": "2026-12-08", "gate": None, "rows": 4}

    def test_a_cell_that_would_run_as_a_formula_is_made_safe(self):
        """@tc TC-TEN01-005-S01"""
        svc, _, _ = make(FakeRead(reasons=[ReasonCount("=HYPERLINK(\"x\")", 1)]))
        assert "'=HYPERLINK" in run(svc.export_csv(actor(), {"metric": "reason"}))[0]

    def test_an_unknown_metric_is_400_and_nothing_is_audited(self):
        """@tc TC-TEN01-005-N01"""
        svc, _, audited = make()
        for metric in (None, "", "errors", "outcome;drop"):
            with pytest.raises(InvalidRequestException):
                run(svc.export_csv(actor(), {"metric": metric}))
        assert audited == []

    def test_the_twenty_first_export_in_a_minute_is_429_for_that_person_only(self):
        """@tc TC-TEN01-005-S02"""
        svc, _, _ = make()
        for _ in range(20):
            run(svc.export_csv(actor(), {"metric": "outcome"}))
        with pytest.raises(RateLimitedException):
            run(svc.export_csv(actor(), {"metric": "outcome"}))
        run(svc.export_csv(actor(subject="u-2"), {"metric": "outcome"}))


class TestDecisionMixAndEnrolled:
    def test_the_decision_mix_tells_roaming_apart_and_adds_up_and_the_tile_counts_enrolled_people(self):
        """@tc TC-TEN01-020-F01"""
        svc, _, _ = make(FakeRead(figures=Figures(60, 30, 7, 3, 180.5, 120.0, 4)))
        r = run(svc.summary(actor(RoleCode.VIEWER), {}))
        mix = {m["outcome"]: m["count"] for m in r["decision_mix"]}
        assert mix == {"matched": 60, "not_matched": 30, "refused": 3, "roaming": 4, "spoof": 3}
        assert sum(mix.values()) == sum(m["count"] for m in r["outcome_mix"]) and r["tiles"]["roaming_filtered"] == 4 and r["tiles"]["enrolled_profiles"] == 42
