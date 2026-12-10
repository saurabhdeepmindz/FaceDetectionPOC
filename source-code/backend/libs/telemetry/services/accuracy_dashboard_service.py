"""
@file     libs/telemetry/services/accuracy_dashboard_service.py
@module   Accuracy and speed dashboard
@description
  AccuracyDashboardService: the parameter table, the two curves, the time of each step and the CSV of each panel.
  In plain words: the tenant Administrator and Viewer read whether the system is within its targets; accuracy figures come only from the latest stored evaluation run, never from gate traffic,
  speed figures are live (the last 7 days of checks); the status of each parameter is set here from the stored value and the target table; platform people are refused.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-001, US-TEN10-002, US-TEN10-003, US-TEN10-004
@subtask  ST-TEN10-001-BE-11
@contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
@owasp   A01 A03 A04 A09 AC-SEC-TEN-17-02
"""
import re
import uuid
from collections import defaultdict, deque
from collections.abc import Awaitable, Callable
from datetime import date, datetime, time, timedelta, timezone
from typing import Any

from libs.cache import RateLimitedException
from libs.common import (
    ClockService,
    CsvSafeTextService,
    ForbiddenException,
    InvalidRequestException,
    Principal,
    RoleCode,
    TenantScope,
)
from libs.telemetry.errors.run_not_found_exception import RunNotFoundException
from libs.telemetry.policies.parameter_target_policy import TARGETS, ParameterTargetPolicy
from libs.telemetry.repositories.accuracy_read.contract import CurvePoint, Live, Run, StepTime

IST = timezone(timedelta(hours=5, minutes=30))
LIVE_DAYS = 7
OLD_AFTER_DAYS = 90
RUN_ROWS = 10
EXPORTS_PER_MINUTE = 20
PANELS = ("parameters", "threshold", "spoof", "steps")
STEP_ORDER = ("capture", "decode", "detect", "liveness", "embed", "search", "record")
RUN_ID = re.compile(r"\d{1,18}\Z", re.ASCII)


def _round(v: float | None, places: int = 2) -> float | None:
    return None if v is None else round(v, places)


class AccuracyDashboardService:
    """
    @class AccuracyDashboardService
    @story US-TEN10-001, US-TEN10-002, US-TEN10-003, US-TEN10-004
    @subtask ST-TEN10-001-BE-11
    @contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
    @owasp A01 A03 A04 A09 AC-SEC-TEN-17-02
    In plain words: `parameters`, `evaluations`, `steps` answer the three panels and `export_csv` the table of one panel; a run id that is not the tenant's is 404; a bad filter is 400 and nothing is read;
    with no run the four accuracy parameters have no value and no status; 90 days exactly is not old.
    @dependencies UnitOfWorkService, AccuracyReadRepository, ParameterTargetPolicy, CsvSafeTextService
    Class RTM: US-TEN10-001, US-TEN10-003 | ST-TEN10-001-BE-11 | C-TEN10-01, C-TEN10-02 | A01 A03 A04 A09
    """

    def __init__(self, unit: Any, read: Callable[[Any], Any], strictness_of: Callable[[uuid.UUID], Awaitable[float]], audit: Any, clock: ClockService | None = None) -> None:
        self._unit, self._read, self._strictness_of, self._audit = unit, read, strictness_of, audit
        self._clock = clock or ClockService()
        self._exports: dict[str, deque[datetime]] = defaultdict(deque)

    @staticmethod
    def _tenant(actor: Principal) -> uuid.UUID:
        try:
            role, tenant = int(actor.role), uuid.UUID(str(actor.tenant_id))  # type: ignore[arg-type]
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        if role not in (int(RoleCode.TENANT_ADMIN), int(RoleCode.VIEWER)):
            raise ForbiddenException("role_not_allowed")
        return tenant

    def _today(self) -> date:
        return self._clock.now_utc().astimezone(IST).date()

    def _window(self) -> tuple[datetime, datetime, date, date]:
        today = self._today()
        first = today - timedelta(days=LIVE_DAYS - 1)
        return datetime.combine(first, time.min, IST), datetime.combine(today + timedelta(days=1), time.min, IST), first, today

    @staticmethod
    def _run_id(query: dict[str, Any]) -> int | None:
        raw = query.get("run")
        if raw in (None, ""):
            return None
        if not isinstance(raw, str) or not RUN_ID.match(raw):
            raise InvalidRequestException([("run", "invalid")])
        return int(raw)

    async def _gather(self, actor: Principal, tenant: uuid.UUID, run_id: int | None, want_steps: bool = False, want_curves: bool = False) -> dict[str, Any]:
        start, end, _, _ = self._window()
        got: dict[str, Any] = {}

        async def act(session: Any) -> None:
            repo = self._read(session)
            runs: list[Run] = await repo.runs(RUN_ROWS)
            got["runs"] = runs
            accuracy = [r for r in runs if r.kind == "accuracy"]
            chosen = None
            if run_id is not None:
                chosen = next((r for r in runs if r.run_id == run_id and r.kind == "accuracy"), None)
                if chosen is None:
                    raise RunNotFoundException()
            elif accuracy:
                chosen = accuracy[0]
            got["run"] = chosen
            got["results"] = await repo.results(chosen.run_id) if chosen else {}
            load = next((r for r in runs if r.kind == "load"), None)
            got["load"] = await repo.results(load.run_id) if load else {}
            got["live"] = await repo.live(start, end)
            if want_curves and chosen:
                got["points"] = await repo.points(chosen.run_id)
            if want_steps:
                got["steps"] = await repo.steps(start, end)

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        return got

    def _rows(self, got: dict[str, Any]) -> list[dict[str, Any]]:
        live: Live = got["live"]
        total = live.checks + live.errors
        values: dict[str, float | None] = {k: got["results"].get(k) for k in ("far", "frr", "apcer", "bpcer")}
        values["avg_ms"], values["p95_ms"] = live.avg_ms, live.p95_ms
        values["throughput"] = got["load"].get("throughput")
        values["errors"] = round(live.errors * 100 / total, 2) if total else got["load"].get("errors")
        rows = []
        for t in TARGETS:
            value = values.get(t.key)
            rows.append({"key": t.key, "name": t.name, "value": _round(value), "unit": t.unit, "target": t.text, "status": ParameterTargetPolicy.status_of(value, t), "source": t.source})
        return rows

    def _source_line(self, got: dict[str, Any]) -> dict[str, Any] | None:
        run: Run | None = got["run"]
        if run is None:
            return None
        return {"run_id": run.run_id, "run_date": run.run_date.isoformat(), "dataset": run.dataset_label, "model_version": run.model_version,
                "genuine_trials": run.genuine_trials, "impostor_trials": run.impostor_trials, "attack_trials": run.attack_trials, "bona_fide_trials": run.bona_fide_trials}

    def _old(self, got: dict[str, Any]) -> bool:
        run: Run | None = got["run"]
        return run is not None and (self._today() - run.run_date).days > OLD_AFTER_DAYS

    def _stamp(self) -> str:
        return self._clock.now_utc().isoformat(timespec="seconds")

    async def parameters(self, actor: Principal, query: dict[str, Any]) -> dict[str, Any]:
        tenant = self._tenant(actor)
        got = await self._gather(actor, tenant, self._run_id(query))
        _, _, first, last = self._window()
        return {"source_line": self._source_line(got), "parameters": self._rows(got), "older_than_90_days": self._old(got), "live_from": first.isoformat(), "live_to": last.isoformat(), "data_to": self._stamp()}

    @staticmethod
    def _curves(points: list[CurvePoint]) -> tuple[list[dict[str, float]], list[dict[str, float]]]:
        threshold = [{"x": p.x, "far": p.a, "frr": p.b} for p in points if p.curve == "threshold"]
        spoof = [{"x": p.x, "apcer": p.a, "bpcer": p.b} for p in points if p.curve == "spoof"]
        return threshold, spoof

    async def evaluations(self, actor: Principal, query: dict[str, Any]) -> dict[str, Any]:
        tenant = self._tenant(actor)
        got = await self._gather(actor, tenant, self._run_id(query), want_curves=True)
        threshold, spoof = self._curves(got.get("points", []))
        runs = [{"run_id": r.run_id, "run_date": r.run_date.isoformat(), "dataset": r.dataset_label, "model_version": r.model_version} for r in got["runs"] if r.kind == "accuracy"]
        chosen = await self._strictness_of(tenant)
        return {"runs": runs, "source_line": self._source_line(got), "threshold_curve": threshold, "spoof_curve": spoof, "chosen_threshold": chosen, "older_than_90_days": self._old(got), "data_to": self._stamp()}

    @staticmethod
    def _step_rows(steps: list[StepTime]) -> tuple[list[dict[str, Any]], float]:
        order = {name: i for i, name in enumerate(STEP_ORDER)}
        rows = [{"step": s.step, "avg_ms": s.avg_ms} for s in sorted(steps, key=lambda s: order.get(s.step, 99))]
        return rows, round(sum(s.avg_ms for s in steps), 1)

    async def steps(self, actor: Principal, query: dict[str, Any]) -> dict[str, Any]:
        tenant = self._tenant(actor)
        got = await self._gather(actor, tenant, None, want_steps=True)
        rows, total = self._step_rows(got["steps"])
        _, _, first, last = self._window()
        return {"steps": rows, "total_ms": total, "from": first.isoformat(), "to": last.isoformat(), "data_to": self._stamp()}

    async def export_csv(self, actor: Principal, query: dict[str, Any]) -> tuple[str, str]:
        tenant = self._tenant(actor)
        panel = query.get("panel")
        if panel not in PANELS:
            raise InvalidRequestException([("panel", "invalid")])
        run_id = self._run_id(query)
        self._limit_exports(str(actor.subject_id))
        got = await self._gather(actor, tenant, run_id, want_steps=panel == "steps", want_curves=panel in ("threshold", "spoof"))
        if panel == "parameters":
            header = ["Parameter", "Value", "Unit", "Target", "Status"]
            rows = [[r["name"], "" if r["value"] is None else r["value"], r["unit"], r["target"], r["status"]] for r in self._rows(got)]
        elif panel == "steps":
            step_rows, total = self._step_rows(got["steps"])
            header, rows = ["Step", "Average ms"], [[r["step"], r["avg_ms"]] for r in step_rows] + ([["total", total]] if step_rows else [])
        else:
            threshold, spoof = self._curves(got.get("points", []))
            if panel == "threshold":
                header, rows = ["Threshold", "FAR %", "FRR %"], [[p["x"], p["far"], p["frr"]] for p in threshold]
            else:
                header, rows = ["Live-person score", "APCER %", "BPCER %"], [[p["x"], p["apcer"], p["bpcer"]] for p in spoof]
        lines = [CsvSafeTextService.line(header), *[CsvSafeTextService.line(r) for r in rows]]
        await self._audit(actor, tenant, "accuracy_exported", {"panel": panel, "run": None if got["run"] is None else got["run"].run_id, "rows": len(rows)})
        return "\ufeff" + "\r\n".join(lines) + "\r\n", f"accuracy-{panel}-{self._today().isoformat()}.csv"

    def _limit_exports(self, who: str) -> None:
        now = self._clock.now_utc()
        window = self._exports[who]
        while window and (now - window[0]).total_seconds() >= 60:
            window.popleft()
        if len(window) >= EXPORTS_PER_MINUTE:
            raise RateLimitedException(retry_after=max(1, 60 - int((now - window[0]).total_seconds())))
        window.append(now)
