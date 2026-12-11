"""
@file     tests/security/test_accuracy_epic_pack.py
@module   Accuracy and speed dashboard
@description
  The test pack of the accuracy and speed epic (R117): isolation, roles, no accuracy from live traffic, build checks.
  In plain words: each tenant reads only its own runs; a platform person is refused on every call; no route can start, store or change a run; live traffic never moves the four accuracy figures; and no third-party chart library has been added.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.2.md
@pseudo-source none (R117)
@lld-synced v0.2
@status   built
@story    US-TEN10-008
@subtask  ST-TEN10-008-IN-01
@owasp    A01 A03 A06 A08 AC-SEC-TEN-17-01 AC-SEC-TEN-17-03 AC-SEC-TEN-17-04 AC-SEC-TEN-17-16
"""
import asyncio
import json
import uuid
from pathlib import Path

import pytest

from apps.admin_api.routers.monitoring.accuracy_router import build_accuracy_router
from apps.recognition_api.routers.telemetry.telemetry_router import router as key_router
from libs.common import FakeClock, ForbiddenException, Principal, RoleCode
from libs.telemetry import AccuracyDashboardService, Live, RunNotFoundException
from libs.telemetry.services.test_accuracy_dashboard_service import NOW, Read, principal

SOURCE = Path(__file__).resolve().parents[3]
TENANT_A, TENANT_B = str(uuid.uuid4()), str(uuid.uuid4())
ACCURACY_FIGURES = ("far", "frr", "apcer", "bpcer")


class RecordingUnit:
    """Records the tenant scope of every database unit, as the row-level rules of the database would read it."""

    def __init__(self):
        self.scopes = []

    async def run(self, scope, steps):
        self.scopes.append(scope)
        for step in steps:
            await step(None)


def service(read=None, unit=None, audit=None):
    async def strictness(tenant):
        return 0.42

    async def record(actor, tenant, event, details):
        if audit is not None:
            audit.append((event, details))

    return AccuracyDashboardService(unit or RecordingUnit(), read or Read(), strictness, record, FakeClock(NOW))


def go(coroutine):
    return asyncio.run(coroutine)


class TestIsolation:
    def test_every_call_reads_with_the_scope_of_the_callers_own_tenant(self):
        """@tc TC-TEN10-008-S01"""
        unit = RecordingUnit()
        svc = service(unit=unit)
        a, b = principal(tenant=TENANT_A), principal(tenant=TENANT_B)
        for who in (a, b):
            go(svc.parameters(who, {}))
            go(svc.evaluations(who, {}))
            go(svc.steps(who, {}))
            go(svc.export_csv(who, {"panel": "parameters"}))
        tenants = [str(s.tenant_id) for s in unit.scopes]
        assert tenants == [TENANT_A] * 4 + [TENANT_B] * 4

    def test_a_run_id_that_is_not_in_the_tenants_own_list_is_not_found_and_nothing_leaks(self):
        """@tc TC-TEN10-008-S02"""
        other_tenants_run = 777
        svc = service()
        for call in (svc.parameters, svc.evaluations):
            with pytest.raises(RunNotFoundException) as caught:
                go(call(principal(tenant=TENANT_A), {"run": str(other_tenants_run)}))
            assert str(other_tenants_run) not in str(getattr(caught.value, "message", "")) and caught.value.http_status == 404
        with pytest.raises(RunNotFoundException):
            go(svc.export_csv(principal(tenant=TENANT_A), {"panel": "threshold", "run": str(other_tenants_run)}))

    def test_a_tenant_in_the_query_is_ignored(self):
        """@tc TC-TEN10-008-S03"""
        unit = RecordingUnit()
        go(service(unit=unit).parameters(principal(tenant=TENANT_A), {"tenant_id": TENANT_B, "tenant": TENANT_B}))
        assert [str(s.tenant_id) for s in unit.scopes] == [TENANT_A]


class TestRoles:
    @pytest.mark.parametrize("role", [RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT])
    def test_a_platform_person_is_refused_on_every_call(self, role):
        """@tc TC-TEN10-008-S04"""
        svc = service()
        who = Principal(kind="user", subject_id=str(uuid.uuid4()), tenant_id=None, role=int(role))
        for call, query in ((svc.parameters, {}), (svc.evaluations, {}), (svc.steps, {}), (svc.export_csv, {"panel": "parameters"})):
            with pytest.raises(ForbiddenException):
                go(call(who, query))

    def test_a_viewer_reads_and_exports(self):
        """@tc TC-TEN10-008-P01"""
        svc = service()
        viewer = principal(role=RoleCode.VIEWER, tenant=TENANT_A)
        assert go(svc.parameters(viewer, {}))["parameters"] and go(svc.export_csv(viewer, {"panel": "spoof"}))[0]

    def test_no_route_of_the_epic_can_start_store_or_change_a_run_or_a_target(self):
        """@tc TC-TEN10-008-S05"""
        admin = build_accuracy_router(service(), None)
        methods = {m for route in [*admin.routes, *key_router.routes] if "accuracy" in getattr(route, "path", "") or "kpis" in getattr(route, "path", "") or "telemetry" in getattr(route, "path", "")
                   for m in route.methods}
        assert methods <= {"GET", "HEAD", "OPTIONS"}
        assert {route.path for route in admin.routes} >= {"/admin/v1/kpis/parameters", "/admin/v1/kpis/evaluations", "/admin/v1/kpis/steps", "/admin/v1/kpis/export"}

    def test_the_export_is_recorded_and_the_numbers_of_a_viewer_are_the_same_as_an_administrators(self):
        """@tc TC-TEN10-008-S06"""
        audit = []
        svc = service(audit=audit)
        a = go(svc.parameters(principal(role=RoleCode.TENANT_ADMIN, tenant=TENANT_A), {}))
        v = go(svc.parameters(principal(role=RoleCode.VIEWER, tenant=TENANT_A), {}))
        assert a == v
        go(svc.export_csv(principal(tenant=TENANT_A), {"panel": "threshold"}))
        assert audit and audit[0][0] == "accuracy_exported"


class TestNoAccuracyFromLiveTraffic:
    def test_the_four_accuracy_figures_do_not_move_with_live_traffic(self):
        """@tc TC-TEN10-008-J01"""
        quiet = service(read=Read(live=Live(0, 0, 0.0, 0.0)))
        busy = service(read=Read(live=Live(1_000_000, 50_000, 900.0, 4000.0)))
        who = principal(tenant=TENANT_A)
        def figures(svc):
            return {r["key"]: r["value"] for r in go(svc.parameters(who, {}))["parameters"] if r["key"] in ACCURACY_FIGURES}
        assert figures(quiet) == figures(busy) and all(v is not None for v in figures(quiet).values())

    def test_with_no_stored_run_the_four_figures_are_empty_however_busy_the_traffic_is(self):
        """@tc TC-TEN10-008-J02"""
        svc = service(read=Read(runs=[], results={}, live=Live(1_000_000, 50_000, 900.0, 4000.0)))
        rows = {r["key"]: r for r in go(svc.parameters(principal(tenant=TENANT_A), {}))["parameters"]}
        assert all(rows[k]["value"] is None for k in ACCURACY_FIGURES)

    def test_the_accuracy_read_code_does_not_touch_the_check_log(self):
        """@tc TC-TEN10-008-J03"""
        text = (SOURCE / "backend/libs/telemetry/services/accuracy_dashboard_service.py").read_text(encoding="utf-8")
        for word in ("CheckLog", "check_log", "recognition_checks"):
            assert word not in text


class TestBuildChecks:
    def test_no_third_party_chart_library_was_added(self):
        """@tc TC-TEN10-008-S07"""
        package = json.loads((SOURCE / "frontend/package.json").read_text(encoding="utf-8"))
        names = {*package.get("dependencies", {}), *package.get("devDependencies", {})}
        assert not {n for n in names if any(w in n.lower() for w in ("chart", "d3", "plot", "visx", "nivo"))}
        chart = (SOURCE / "frontend/src/features/monitoring/components/AccuracyChart/AccuracyChart.tsx").read_text(encoding="utf-8")
        assert "recharts" not in chart and "from 'd3" not in chart  # the graphs are drawn by the page itself

    def test_the_release_gate_makes_the_bill_of_materials_and_the_lock_file_exists(self):
        """@tc TC-TEN10-008-S08"""
        assert "gate_sbom.py" in (SOURCE / "Jenkinsfile").read_text(encoding="utf-8")
        assert (SOURCE / "frontend/package-lock.json").exists()
