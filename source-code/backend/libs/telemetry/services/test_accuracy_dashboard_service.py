"""
@file     libs/telemetry/services/test_accuracy_dashboard_service.py
@module   Accuracy and speed dashboard
@description
  Tests of the parameter table, the curves, the step times and the CSV of the Accuracy and Speed Dashboard.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-001, US-TEN10-003, US-TEN10-004
@subtask  ST-TEN10-001-BE-13
@contract C-TEN10-01, C-TEN10-02, C-TEN10-04
@owasp   A01 A03 A04 AC-SEC-TEN-17-02
"""
import asyncio
import uuid
from datetime import UTC, date, datetime

import pytest

from libs.cache import RateLimitedException
from libs.common import FakeClock, ForbiddenException, InvalidRequestException, Principal, RoleCode
from libs.telemetry import (
    TARGETS,
    AccuracyDashboardService,
    CurvePoint,
    Live,
    ParameterTargetPolicy,
    Run,
    RunNotFoundException,
    StepTime,
)

TENANT = str(uuid.uuid4())
NOW = datetime(2026, 12, 8, 10, tzinfo=UTC)


class Unit:
    async def run(self, scope, steps):
        for s in steps:
            await s(None)


class Read:
    def __init__(self, runs=None, results=None, load=None, live=None, steps=None, points=None):
        self.r = runs if runs is not None else [Run(2, "accuracy", date(2026, 11, 10), "ABC set", 100, 200, 50, 50, "m1"), Run(1, "accuracy", date(2026, 8, 5), "old", 10, 10, 5, 5, "m0"), Run(3, "load", date(2026, 11, 20), "load", 0, 0, 0, 0, "m1")]
        self.res = results if results is not None else {2: {"far": 0.04, "frr": 1.8, "apcer": 0.9, "bpcer": 2.1}, 1: {"far": 0.5}, 3: {"throughput": 19.0}}
        self.live_ = live if live is not None else Live(997, 3, 151.0, 212.0)
        self.st = steps if steps is not None else [StepTime("search", 28.0), StepTime("capture", 12.0)]
        self.pts = points if points is not None else [CurvePoint("threshold", 0.4, 0.4, 1.3), CurvePoint("spoof", 0.7, 1.0, 2.0)]
        self.asked = []

    def __call__(self, session):
        return self

    async def runs(self, limit):
        return self.r

    async def results(self, run_id):
        self.asked.append(run_id)
        return self.res.get(run_id, {})

    async def points(self, run_id):
        return self.pts

    async def live(self, start, end):
        self.start, self.end = start, end
        return self.live_

    async def steps(self, start, end):
        return self.st


def principal(role=RoleCode.TENANT_ADMIN, tenant=TENANT):
    return Principal(kind="user", subject_id=str(uuid.uuid4()), tenant_id=tenant, role=int(role))


def make(read=None, now=NOW):
    audit = []

    async def strictness(tenant):
        return 0.42

    async def record(actor, tenant, event, details):
        audit.append((event, details))

    r = read or Read()
    return AccuracyDashboardService(Unit(), r, strictness, record, FakeClock(now)), r, audit


def run(c):
    return asyncio.run(c)


class TestParameters:
    def test_eight_parameters_with_value_target_and_a_status_set_here(self):
        """@tc TC-TEN10-001-J10"""
        s, _, _ = make()
        out = run(s.parameters(principal(), {}))
        rows = {r["key"]: r for r in out["parameters"]}
        assert [r["key"] for r in out["parameters"]] == [t.key for t in TARGETS] and len(rows) == 8
        assert (rows["far"]["value"], rows["far"]["status"], rows["far"]["target"]) == (0.04, "met", "below 0.1%")
        assert rows["apcer"]["status"] == "close_to_limit" and rows["frr"]["status"] == "met"
        assert (rows["avg_ms"]["value"], rows["p95_ms"]["status"], rows["throughput"]["value"], rows["throughput"]["status"]) == (151.0, "close_to_limit", 19.0, "met")  # 212 ms is 85 percent of 250: the 80 percent rule says close to the limit (the HF page shows Met)
        assert (rows["errors"]["value"], rows["errors"]["status"]) == (0.3, "not_met")
        assert out["source_line"]["run_date"] == "2026-11-10" and out["older_than_90_days"] is False

    def test_no_run_means_no_accuracy_value_and_no_status_but_the_live_ones_stay(self):
        """@tc TC-TEN10-001-J11"""
        s, _, _ = make(Read(runs=[]))
        out = run(s.parameters(principal(), {}))
        rows = {r["key"]: r for r in out["parameters"]}
        assert all((rows[k]["value"], rows[k]["status"]) == (None, "not_available") for k in ("far", "frr", "apcer", "bpcer", "throughput"))
        assert rows["avg_ms"]["status"] == "met" and out["source_line"] is None and out["older_than_90_days"] is False

    def test_accuracy_figures_come_only_from_the_stored_run_never_from_traffic(self):
        """@tc TC-TEN10-001-S10"""
        s, r, _ = make(Read(live=Live(5000, 0, 100.0, 100.0)))
        rows = {x["key"]: x for x in run(s.parameters(principal(), {}))["parameters"]}
        assert rows["far"]["value"] == 0.04 and r.asked == [2, 3]  # only the run and the load run were read

    def test_a_chosen_run_is_used_and_another_tenants_or_unknown_run_is_404(self):
        """@tc TC-TEN10-001-J12"""
        s, _, _ = make()
        assert run(s.parameters(principal(), {"run": "1"}))["source_line"]["run_id"] == 1
        for bad in ("99", "3"):
            with pytest.raises(RunNotFoundException):
                run(s.parameters(principal(), {"run": bad}))
        for bad in ("x", "-1", "1.5"):
            with pytest.raises(InvalidRequestException):
                run(s.parameters(principal(), {"run": bad}))

    def test_an_old_run_is_flagged_by_the_server_and_90_days_exactly_is_not_old(self):
        """@tc TC-TEN10-003-J10"""
        s, _, _ = make()
        assert run(s.parameters(principal(), {"run": "1"}))["older_than_90_days"] is True
        edge = [Run(5, "accuracy", date(2026, 9, 9), "edge", 1, 1, 1, 1, "m")]
        s2, _, _ = make(Read(runs=edge, results={5: {}}))
        assert run(s2.parameters(principal(), {}))["older_than_90_days"] is False  # 90 days before 2026-12-08
        s3, _, _ = make(Read(runs=[Run(5, "accuracy", date(2026, 9, 8), "edge", 1, 1, 1, 1, "m")], results={5: {}}))
        assert run(s3.parameters(principal(), {}))["older_than_90_days"] is True

    def test_live_figures_are_for_the_last_seven_ist_days(self):
        """@tc TC-TEN10-002-J10"""
        s, r, _ = make()
        out = run(s.parameters(principal(), {}))
        assert (out["live_from"], out["live_to"]) == ("2026-12-02", "2026-12-08") and r.start.utcoffset().total_seconds() == 19800

    def test_roles(self):
        """@tc TC-TEN10-001-S11"""
        s, r, _ = make()
        assert run(s.parameters(principal(RoleCode.VIEWER), {}))["parameters"]
        for role in (RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT):
            with pytest.raises(ForbiddenException):
                run(s.parameters(principal(role, None), {}))
        with pytest.raises(ForbiddenException):
            run(s.parameters(principal(tenant="not-a-uuid"), {}))
        assert r.asked.count(2) == 1


class TestStatusRule:
    @pytest.mark.parametrize(("value", "status"), [(None, "not_available"), (0.0, "met"), (0.0799, "met"), (0.08, "close_to_limit"), (0.0999, "close_to_limit"), (0.1, "not_met"), (5, "not_met")])
    def test_a_ceiling(self, value, status):
        """@tc TC-TEN10-001-J13"""
        assert ParameterTargetPolicy.status_of(value, next(t for t in TARGETS if t.key == "far")) == status

    @pytest.mark.parametrize(("value", "status"), [(14.9, "not_met"), (15, "met"), (25, "met"), (25.1, "not_met"), (None, "not_available")])
    def test_a_range(self, value, status):
        """@tc TC-TEN10-001-J14"""
        assert ParameterTargetPolicy.status_of(value, next(t for t in TARGETS if t.key == "throughput")) == status


class TestCurvesStepsAndCsv:
    def test_the_curves_the_run_and_the_strictness_in_force(self):
        """@tc TC-TEN10-003-J11"""
        s, _, _ = make()
        out = run(s.evaluations(principal(), {}))
        assert out["threshold_curve"] == [{"x": 0.4, "far": 0.4, "frr": 1.3}] and out["spoof_curve"] == [{"x": 0.7, "apcer": 1.0, "bpcer": 2.0}]
        assert out["chosen_threshold"] == 0.42 and [r["run_id"] for r in out["runs"]] == [2, 1] and out["source_line"]["run_id"] == 2

    def test_no_run_gives_empty_curves(self):
        """@tc TC-TEN10-003-J12"""
        s, _, _ = make(Read(runs=[]))
        out = run(s.evaluations(principal(), {}))
        assert out["runs"] == [] and out["threshold_curve"] == [] and out["spoof_curve"] == [] and out["source_line"] is None

    def test_steps_come_in_order_with_their_total(self):
        """@tc TC-TEN10-002-J11"""
        s, _, _ = make()
        out = run(s.steps(principal(), {}))
        assert out["steps"] == [{"step": "capture", "avg_ms": 12.0}, {"step": "search", "avg_ms": 28.0}] and out["total_ms"] == 40.0

    def test_csv_of_each_panel_matches_the_json_and_is_audited(self):
        """@tc TC-TEN10-004-J10"""
        s, _, audit = make()
        text, name = run(s.export_csv(principal(), {"panel": "parameters"}))
        assert name == "accuracy-parameters-2026-12-08.csv" and text.startswith("\ufeffParameter,Value,Unit,Target,Status\r\n")
        assert "FAR (false accept rate),0.04,%,below 0.1%,met" in text
        assert run(s.export_csv(principal(), {"panel": "threshold"}))[0].splitlines()[1] == "0.4,0.4,1.3"
        assert run(s.export_csv(principal(), {"panel": "spoof"}))[0].splitlines()[1] == "0.7,1.0,2.0"
        steps = run(s.export_csv(principal(), {"panel": "steps"}))[0].splitlines()
        assert steps[-1] == "total,40.0" and [e[0] for e in audit] == ["accuracy_exported"] * 4

    def test_csv_with_no_data_is_the_header_only(self):
        """@tc TC-TEN10-004-J11"""
        s, _, _ = make(Read(runs=[], steps=[], points=[]))
        assert run(s.export_csv(principal(), {"panel": "threshold"}))[0].splitlines() == ["\ufeffThreshold,FAR %,FRR %"]
        assert run(s.export_csv(principal(), {"panel": "steps"}))[0].splitlines() == ["\ufeffStep,Average ms"]

    def test_an_unknown_panel_is_400_and_more_than_twenty_exports_a_minute_is_429(self):
        """@tc TC-TEN10-004-S10"""
        s, _, _ = make()
        with pytest.raises(InvalidRequestException):
            run(s.export_csv(principal(), {"panel": "x"}))
        who = principal()
        for _ in range(20):
            run(s.export_csv(who, {"panel": "steps"}))
        with pytest.raises(RateLimitedException):
            run(s.export_csv(who, {"panel": "steps"}))
        run(s.export_csv(principal(), {"panel": "steps"}))  # another person is not limited

    def test_a_platform_person_cannot_export(self):
        """@tc TC-TEN10-004-S11"""
        s, _, audit = make()
        with pytest.raises(ForbiddenException):
            run(s.export_csv(principal(RoleCode.PLATFORM_SUPPORT, None), {"panel": "steps"}))
        assert audit == []
