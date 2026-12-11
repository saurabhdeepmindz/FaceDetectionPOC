"""
@file     libs/telemetry/services/dashboard_service.py
@module   Tenant dashboard
@description
  DashboardService: the figures of the tenant dashboard for a period and a gate, the series of its graphs and the CSV of a panel.
  In plain words: the tenant Administrator and Viewer read their own tenant's checks (verify and identify) as tiles, an outcome mix, refusals by reason, checks and response times over time and the month's allowance; platform people are refused.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-003, US-TEN01-004, US-TEN01-005, US-TEN01-007
@subtask  ST-TEN01-003-BE-04
@contract C-TEN01-03, C-TEN01-04, C-TEN01-05
@owasp   A01 A03 A04 A09 AC-SEC-TEN-03-01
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
from libs.telemetry.repositories.dashboard_read.contract import (
    Extras,
    Figures,
    Gate,
    ReasonCount,
    Series,
    Window,
)

DAY_FORM = re.compile(r"\d{4}-\d{2}-\d{2}\Z", re.ASCII)
GATE_FORM = re.compile(r"[A-Za-z0-9_.-]{1,100}\Z", re.ASCII)
IST = timezone(timedelta(hours=5, minutes=30))
KEPT_DAYS = 92
DEFAULT_DAYS = 7
TARGET_MS = 250
REASON_ROWS = 20
EXPORTS_PER_MINUTE = 20
METRICS = ("outcome", "reason", "checks", "latency")


def _share(part: int, whole: int) -> int:
    return 0 if whole <= 0 else (part * 100 + whole // 2) // whole


class DashboardService:
    """
    @class DashboardService
    @story US-TEN01-003, US-TEN01-004, US-TEN01-005, US-TEN01-007
    @subtask ST-TEN01-003-BE-04
    @contract C-TEN01-03, C-TEN01-04, C-TEN01-05, C-TEN01-06
    @owasp A01 A03 A04 A09 AC-SEC-TEN-03-01
    In plain words: `summary` gives the tiles and panels, `series` the graph points, `export_csv` the table of one panel; the tenant is the session's, a gate must be one of the tenant's groups, a bad filter is 400 and nothing is read.
    @dependencies UnitOfWorkService, DashboardReadRepository, CsvSafeTextService
    Class RTM: US-TEN01-003, US-TEN01-004, US-TEN01-005 | ST-TEN01-003-BE-04 | C-TEN01-03, C-TEN01-04, C-TEN01-05 | A01 A03 A09
    """

    def __init__(
        self,
        unit: Any,
        read: Callable[[Any], Any],
        status_of: Callable[[uuid.UUID], Awaitable[str | None]],
        usage_of: Callable[[Any, uuid.UUID], Awaitable[tuple[int | None, int]]],
        audit: Any,
        clock: ClockService | None = None,
        default_days_of: Callable[[uuid.UUID], Awaitable[int]] | None = None,
    ) -> None:
        self._unit, self._read, self._status_of, self._usage_of, self._audit = unit, read, status_of, usage_of, audit
        self._default_days_of = default_days_of  # the value in force for the tenant (EPIC-PLT-05); None keeps the fixed 7 days
        self._clock = clock or ClockService()
        self._exports: dict[str, deque[datetime]] = defaultdict(deque)

    def _today(self) -> date:
        return self._clock.now_utc().astimezone(IST).date()

    @staticmethod
    def _tenant(actor: Principal) -> uuid.UUID:
        try:
            role, tenant = int(actor.role), uuid.UUID(str(actor.tenant_id))  # type: ignore[arg-type]
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        if role not in (int(RoleCode.TENANT_ADMIN), int(RoleCode.VIEWER)):
            raise ForbiddenException("role_not_allowed")
        return tenant

    async def _days(self, tenant: uuid.UUID) -> int:
        return DEFAULT_DAYS if self._default_days_of is None else await self._default_days_of(tenant)

    def _window(self, query: dict[str, Any], default_days: int = DEFAULT_DAYS) -> tuple[Window, date, date]:
        today = self._today()
        problems: list[tuple[str, str]] = []
        days: dict[str, date] = {}
        for name, fallback in (("from", today - timedelta(days=default_days - 1)), ("to", today)):
            value = query.get(name)
            if value is None or value == "":
                days[name] = fallback
            elif isinstance(value, str) and DAY_FORM.match(value):
                try:
                    days[name] = date.fromisoformat(value)
                except ValueError:
                    problems.append((name, "invalid"))
            else:
                problems.append((name, "invalid"))
        gate = query.get("gate")
        if gate in (None, ""):
            gate = None
        elif not isinstance(gate, str) or not GATE_FORM.match(gate):
            problems.append(("gate", "invalid"))
        if problems:
            raise InvalidRequestException(problems)
        first, last = days["from"], days["to"]
        if first > last:
            raise InvalidRequestException([("from", "after_to")])
        if last > today or first < today - timedelta(days=KEPT_DAYS):
            raise InvalidRequestException([("to" if last > today else "from", "out_of_range")])
        return Window(datetime.combine(first, time.min, IST), datetime.combine(last + timedelta(days=1), time.min, IST), gate), first, last

    @staticmethod
    def _step(query: dict[str, Any], first: date, last: date) -> str:
        step = query.get("step")
        if step in (None, ""):
            return "hour" if (last - first).days < 3 else "day"
        if step not in ("hour", "day"):
            raise InvalidRequestException([("step", "invalid")])
        return str(step)

    @staticmethod
    def _check_gate(window: Window, gates: list[Gate]) -> None:
        if window.gate is not None and window.gate not in {g.gate_id for g in gates}:
            raise InvalidRequestException([("gate", "unknown")])

    async def _read_all(self, actor: Principal, tenant: uuid.UUID, window: Window, first: date, last: date, step: str | None, with_extras: bool = False) -> dict[str, Any]:
        got: dict[str, Any] = {}

        async def act(session: Any) -> None:
            repo = self._read(session)
            got["gates"] = await repo.gates()
            self._check_gate(window, got["gates"])
            got["figures"] = await repo.figures(window)
            got["reasons"] = await repo.reasons(window, REASON_ROWS)
            got["has_data"] = await repo.has_data()
            if with_extras:
                got["extras"] = await repo.extras(window)
                got["enrolled"] = await repo.enrolled()
            got["usage"] = await self._usage_of(session, tenant)
            if step is not None:
                got["series"] = await repo.series(window, step)

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        return got

    @staticmethod
    def _mix(f: Figures) -> list[dict[str, Any]]:
        calls = f.matched + f.not_matched + f.refused + f.spoof
        return [{"outcome": k, "count": n, "share_percent": _share(n, calls)} for k, n in (("matched", f.matched), ("not_matched", f.not_matched), ("refused", f.refused), ("spoof", f.spoof))]

    @staticmethod
    def _decision_mix(f: Figures) -> list[dict[str, Any]]:
        """R127: the five-part mix of the tenant dashboard donut; roaming is told apart from the other refusals, so the parts add up to the same total as `outcome_mix`."""
        calls = f.matched + f.not_matched + f.refused + f.spoof
        other = max(0, f.refused - f.roaming)
        return [{"outcome": k, "count": n, "share_percent": _share(n, calls)} for k, n in (("matched", f.matched), ("not_matched", f.not_matched), ("refused", other), ("roaming", f.roaming), ("spoof", f.spoof))]

    @staticmethod
    def _reasons(rows: list[ReasonCount]) -> list[dict[str, Any]]:
        total = sum(r.count for r in rows)
        return [{"reason": r.reason, "count": r.count, "share_percent": _share(r.count, total)} for r in rows]

    @staticmethod
    def _extras(x: Extras) -> dict[str, Any]:
        """Spoofs by reason, the busiest minute (IST, null when there is no call) and the server-error count."""
        return {
            "spoof_reasons": [{"reason": r.reason, "count": r.count} for r in x.spoof_reasons],
            "busiest": None if x.busiest_at is None else {"at": x.busiest_at.isoformat(timespec="minutes"), "checks": x.busiest_checks},
            "server_errors": x.server_errors,
        }

    @staticmethod
    def _points(series: Series) -> list[dict[str, Any]]:
        return [{"at": p.at.isoformat(timespec="minutes"), "checks": p.checks, "avg_ms": p.avg_ms, "p95_ms": p.p95_ms} for p in series.points]

    async def summary(self, actor: Principal, query: dict[str, Any]) -> dict[str, Any]:
        tenant = self._tenant(actor)
        window, first, last = self._window(query, await self._days(tenant))
        got = await self._read_all(actor, tenant, window, first, last, None, True)
        f: Figures = got["figures"]
        checks, refused = f.matched + f.not_matched, f.refused + f.spoof
        limit, used = got["usage"]
        return {
            "from": first.isoformat(), "to": last.isoformat(), "gate": window.gate,
            "tiles": {"checks": checks, "spoofs_blocked": f.spoof, "refused": refused, "refused_percent": _share(refused, checks + refused), "latency_p95_ms": f.p95_ms, "latency_avg_ms": f.avg_ms, "target_ms": TARGET_MS,
                      "roaming_filtered": f.roaming, "enrolled_profiles": int(got.get("enrolled", 0))},
            "outcome_mix": self._mix(f), "decision_mix": self._decision_mix(f), "reasons": self._reasons(got["reasons"]),
            "allowance": {"limit": limit or 0, "used": used, "percent": _share(used, limit or 0)},
            "extras": self._extras(got["extras"]),
            "has_data": bool(got["has_data"]), "tenant_status": await self._status_of(tenant) or "active",
            "gates": [{"id": g.gate_id, "name": g.name} for g in got["gates"]], "data_to": self._clock.now_utc().isoformat(timespec="seconds"),
        }

    async def series(self, actor: Principal, query: dict[str, Any]) -> dict[str, Any]:
        tenant = self._tenant(actor)
        window, first, last = self._window(query, await self._days(tenant))
        step = self._step(query, first, last)
        got = await self._read_all(actor, tenant, window, first, last, step)
        return {"step": step, "from": first.isoformat(), "to": last.isoformat(), "gate": window.gate, "target_ms": TARGET_MS, "points": self._points(got["series"]), "data_to": self._clock.now_utc().isoformat(timespec="seconds")}

    async def export_csv(self, actor: Principal, query: dict[str, Any]) -> tuple[str, str]:
        tenant = self._tenant(actor)
        metric = query.get("metric")
        if metric not in METRICS:
            raise InvalidRequestException([("metric", "invalid")])
        window, first, last = self._window(query, await self._days(tenant))
        step = self._step(query, first, last)
        self._limit_exports(str(actor.subject_id))
        got = await self._read_all(actor, tenant, window, first, last, step if metric in ("checks", "latency") else None)
        if metric == "outcome":
            header, rows = ["Outcome", "Count", "Share %"], [[m["outcome"], m["count"], m["share_percent"]] for m in self._mix(got["figures"])]
        elif metric == "reason":
            header, rows = ["Reason code", "Count", "Share %"], [[r["reason"], r["count"], r["share_percent"]] for r in self._reasons(got["reasons"])]
        elif metric == "checks":
            header, rows = ["Time (IST)", "Checks"], [[p["at"].replace("T", " "), p["checks"]] for p in self._points(got["series"])]
        else:
            header, rows = ["Time (IST)", "Average ms", "p95 ms"], [[p["at"].replace("T", " "), p["avg_ms"] if p["avg_ms"] is not None else "", p["p95_ms"] if p["p95_ms"] is not None else ""] for p in self._points(got["series"])]
        lines = [CsvSafeTextService.line(header), *[CsvSafeTextService.line(r) for r in rows]]
        await self._audit(actor, tenant, "dashboard_exported", {"metric": metric, "from": first.isoformat(), "to": last.isoformat(), "gate": window.gate, "rows": len(rows)})
        name = f"dashboard-{metric}-{first.isoformat()}" + ("" if first == last else f"-{last.isoformat()}") + ".csv"
        return "\ufeff" + "\r\n".join(lines) + "\r\n", name

    def _limit_exports(self, who: str) -> None:
        now = self._clock.now_utc()
        window = self._exports[who]
        while window and (now - window[0]).total_seconds() >= 60:
            window.popleft()
        if len(window) >= EXPORTS_PER_MINUTE:
            raise RateLimitedException(retry_after=max(1, 60 - int((now - window[0]).total_seconds())))
        window.append(now)
