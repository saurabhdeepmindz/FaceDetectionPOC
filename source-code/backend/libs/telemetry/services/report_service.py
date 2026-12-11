"""
@file     libs/telemetry/services/report_service.py
@module   Reports
@description
  ReportService: the CSV reports a tenant Administrator downloads: checks by day, refusals by reason and a period summary.
  In plain words: the report is built at once from the same counted checks as the dashboard (no photo, no template, no key, no person); a period is at most 31 days within the 92 kept; a gate must be one of the tenant's groups; every download is noted in the audit trail.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-001
@subtask  ST-API06-001-BE-01
@contract C-API06-01
@owasp   A01 A03 A04 A09
"""
import re
import uuid
from collections import defaultdict, deque
from collections.abc import Callable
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
from libs.telemetry.repositories.dashboard_read.contract import Window

DAY_FORM = re.compile(r"\d{4}-\d{2}-\d{2}\Z", re.ASCII)
GATE_FORM = re.compile(r"[A-Za-z0-9_.-]{1,100}\Z", re.ASCII)
IST = timezone(timedelta(hours=5, minutes=30))
KEPT_DAYS = 92
MAX_DAYS = 31
REPORTS = ("checks_by_day", "refusals_by_reason", "summary")
REASON_ROWS = 50
REPORTS_PER_MINUTE = 6


def _share(part: int, whole: int) -> int:
    return 0 if whole <= 0 else (part * 100 + whole // 2) // whole


class ReportService:
    """
    @class ReportService
    @story US-API06-001
    @subtask ST-API06-001-BE-01
    @contract C-API06-01
    @owasp A01 A03 A04 A09
    In plain words: `build` returns the CSV text and a file name for one report type; only the tenant Administrator may ask; the tenant is the session's; a bad type, day, gate or a period over 31 days is 400 and nothing is read.
    @dependencies UnitOfWorkService, DashboardReadRepository, CsvSafeTextService
    Class RTM: US-API06-001 | ST-API06-001-BE-01 | C-API06-01 | A01 A03 A09
    """

    def __init__(self, unit: Any, read: Callable[[Any], Any], audit: Any, clock: ClockService | None = None) -> None:
        self._unit, self._read, self._audit = unit, read, audit
        self._clock = clock or ClockService()
        self._asked: dict[str, deque[datetime]] = defaultdict(deque)

    @staticmethod
    def _tenant(actor: Principal) -> uuid.UUID:
        try:
            role, tenant = int(actor.role), uuid.UUID(str(actor.tenant_id))  # type: ignore[arg-type]
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        if role != int(RoleCode.TENANT_ADMIN):
            raise ForbiddenException("role_not_allowed")
        return tenant

    def _window(self, query: dict[str, Any]) -> tuple[Window, date, date]:
        today = self._clock.now_utc().astimezone(IST).date()
        problems: list[tuple[str, str]] = []
        days: dict[str, date] = {}
        for name, fallback in (("from", today - timedelta(days=MAX_DAYS - 1)), ("to", today)):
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
        if (last - first).days + 1 > MAX_DAYS:
            raise InvalidRequestException([("from", "period_too_long")])
        return Window(datetime.combine(first, time.min, IST), datetime.combine(last + timedelta(days=1), time.min, IST), gate), first, last

    def _limit(self, who: str) -> None:
        now = self._clock.now_utc()
        window = self._asked[who]
        while window and (now - window[0]).total_seconds() >= 60:
            window.popleft()
        if len(window) >= REPORTS_PER_MINUTE:
            raise RateLimitedException(retry_after=max(1, 60 - int((now - window[0]).total_seconds())))
        window.append(now)

    async def gates(self, actor: Principal) -> list[dict[str, str]]:
        """The tenant's active groups (id and name) for the gate choice of the Reports page; tenant Administrator only."""
        tenant = self._tenant(actor)
        found: list[Any] = []

        async def act(session: Any) -> None:
            found.extend(await self._read(session).gates())

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        return [{"id": g.gate_id, "name": g.name} for g in found]

    def plan(self, actor: Principal, query: dict[str, Any]) -> tuple[str, date, date, str | None]:
        """R120: the checked type, the first and last day and the gate of a report request; nothing is built and nothing counted. Same refusals as `build`."""
        self._tenant(actor)
        kind = query.get("type")
        if kind not in REPORTS:
            raise InvalidRequestException([("type", "invalid")])
        window, first, last = self._window(query)
        return kind, first, last, window.gate

    async def build(self, actor: Principal, query: dict[str, Any], *, rate_limited: bool = True, event: str = "report_downloaded") -> tuple[str, str]:
        tenant = self._tenant(actor)
        kind = query.get("type")
        if kind not in REPORTS:
            raise InvalidRequestException([("type", "invalid")])
        window, first, last = self._window(query)
        if rate_limited:
            self._limit(str(actor.subject_id))
        got: dict[str, Any] = {}

        async def act(session: Any) -> None:
            repo = self._read(session)
            if window.gate is not None and window.gate not in {g.gate_id for g in await repo.gates()}:
                raise InvalidRequestException([("gate", "unknown")])
            if kind == "checks_by_day":
                got["series"] = await repo.series(window, "day")
            elif kind == "refusals_by_reason":
                got["reasons"] = await repo.reasons(window, REASON_ROWS)
            else:
                got["figures"] = await repo.figures(window)

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        if kind == "checks_by_day":
            header = ["Day (IST)", "Checks", "Average ms", "p95 ms"]
            rows = [[p.at.date().isoformat(), p.checks, "" if p.avg_ms is None else round(p.avg_ms), "" if p.p95_ms is None else round(p.p95_ms)] for p in got["series"].points]
        elif kind == "refusals_by_reason":
            total = sum(r.count for r in got["reasons"])
            header = ["Reason code", "Count", "Share %"]
            rows = [[r.reason, r.count, _share(r.count, total)] for r in got["reasons"]]
        else:
            f = got["figures"]
            calls = f.matched + f.not_matched + f.refused + f.spoof
            header = ["Measure", "Value"]
            rows = [["Matched", f.matched], ["Not matched", f.not_matched], ["Refused", f.refused], ["Spoof blocked", f.spoof], ["All checks", calls], ["Average ms", "" if f.avg_ms is None else round(f.avg_ms)], ["p95 ms", "" if f.p95_ms is None else round(f.p95_ms)]]
        lines = [CsvSafeTextService.line(["Period", f"{first.isoformat()} to {last.isoformat()}", "Gate", window.gate or "all"]), CsvSafeTextService.line(header), *[CsvSafeTextService.line(r) for r in rows]]
        await self._audit(actor, tenant, event, {"type": kind, "from": first.isoformat(), "to": last.isoformat(), "gate": window.gate, "rows": len(rows)})
        return "\ufeff" + "\r\n".join(lines) + "\r\n", f"report-{kind}-{first.isoformat()}-{last.isoformat()}.csv"
