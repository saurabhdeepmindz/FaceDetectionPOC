"""
@file     libs/telemetry/services/platform_dashboard_service.py
@module   Platform dashboard
@description
  PlatformDashboardService: the platform-wide figures and graphs over the checks of all tenants, or of one.
  In plain words: a platform administrator (or support person) sees tiles, how checks ended, how fast the answers came and which tenants are busiest; every number is a count or a time, never a person, name, photo or face; a tenant person is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-020, US-PLT03-021
@subtask  ST-PLT03-020-BE-06
@contract C-PLT03-20
@owasp   A01 A03 A04 AC-SEC-PLT-02-01
"""
import re
import uuid
from collections.abc import Callable
from datetime import date, datetime, time, timedelta, timezone
from typing import Any

from libs.common import ClockService, ForbiddenException, InvalidRequestException, Principal, RoleCode, TenantScope
from libs.telemetry.repositories.platform_dashboard_read.contract import PlatformFigures, PlatformWindow

DAY_FORM = re.compile(r"\d{4}-\d{2}-\d{2}\Z", re.ASCII)
IST = timezone(timedelta(hours=5, minutes=30))
KEPT_DAYS = 92
DEFAULT_DAYS = 7
TARGET_MS = 250
TENANT_ROWS = 10
REASON_ROWS = 10


def _share(part: int, whole: int) -> int:
    return 0 if whole <= 0 else (part * 100 + whole // 2) // whole


class PlatformDashboardService:
    """
    @class PlatformDashboardService
    @story US-PLT03-020, US-PLT03-021
    @subtask ST-PLT03-020-BE-06
    @contract C-PLT03-20
    @owasp A01 A03 A04 AC-SEC-PLT-02-01
    In plain words: `summary` gives the tiles, the outcome mix, the refusal reasons and the busiest tenants; `series` gives the points of the response-time and checks graphs; both are read-only and 403 for a tenant person; a bad date or tenant is 400.
    @dependencies UnitOfWorkService, PlatformDashboardReadRepository
    Class RTM: US-PLT03-020 | ST-PLT03-020-BE-06 | C-PLT03-20 | A01 A03 A04
    """

    def __init__(self, unit: Any, read: Callable[[Any], Any], clock: ClockService | None = None) -> None:
        self._unit, self._read = unit, read
        self._clock = clock or ClockService()

    @staticmethod
    def _platform(actor: Principal) -> None:
        try:
            role = int(actor.role)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            raise ForbiddenException("role_not_allowed") from None
        if role not in (int(RoleCode.PLATFORM_SUPER_ADMIN), int(RoleCode.PLATFORM_SUPPORT)):
            raise ForbiddenException("role_not_allowed")

    def _window(self, query: dict[str, Any]) -> tuple[PlatformWindow, date, date]:
        today = self._clock.now_utc().astimezone(IST).date()
        problems: list[tuple[str, str]] = []
        days: dict[str, date] = {}
        for name, fallback in (("from", today - timedelta(days=DEFAULT_DAYS - 1)), ("to", today)):
            value = query.get(name)
            if value in (None, ""):
                days[name] = fallback
            elif isinstance(value, str) and DAY_FORM.match(value):
                try:
                    days[name] = date.fromisoformat(value)
                except ValueError:
                    problems.append((name, "invalid"))
            else:
                problems.append((name, "invalid"))
        tenant: uuid.UUID | None = None
        raw = query.get("tenant")
        if raw not in (None, ""):
            try:
                tenant = uuid.UUID(str(raw))
            except ValueError:
                problems.append(("tenant", "invalid"))
        if problems:
            raise InvalidRequestException(problems)
        first, last = days["from"], days["to"]
        if first > last:
            raise InvalidRequestException([("from", "after_to")])
        if last > today or first < today - timedelta(days=KEPT_DAYS):
            raise InvalidRequestException([("to" if last > today else "from", "out_of_range")])
        return PlatformWindow(datetime.combine(first, time.min, IST), datetime.combine(last + timedelta(days=1), time.min, IST), tenant), first, last

    @staticmethod
    def _step(query: dict[str, Any], first: date, last: date) -> str:
        step = query.get("step")
        if step in (None, ""):
            return "hour" if (last - first).days < 3 else "day"
        if step not in ("hour", "day"):
            raise InvalidRequestException([("step", "invalid")])
        return str(step)

    @staticmethod
    def _mix(f: PlatformFigures) -> list[dict[str, Any]]:
        calls = f.matched + f.not_matched + f.refused + f.roaming + f.spoof
        return [{"outcome": k, "count": n, "share_percent": _share(n, calls)} for k, n in (("matched", f.matched), ("not_matched", f.not_matched), ("refused", f.refused), ("roaming", f.roaming), ("spoof", f.spoof))]

    async def summary(self, actor: Principal, query: dict[str, Any]) -> dict[str, Any]:
        self._platform(actor)
        window, first, last = self._window(query)
        got: dict[str, Any] = {}

        async def act(session: Any) -> None:
            repo = self._read(session)
            got["tenants"] = await repo.tenants()
            if window.tenant is not None and window.tenant not in {t.tenant_id for t in got["tenants"]}:
                raise InvalidRequestException([("tenant", "unknown")])
            got["figures"] = await repo.figures(window)
            got["reasons"] = await repo.reasons(window, REASON_ROWS)
            got["rows"] = await repo.tenant_rows(window, TENANT_ROWS)

        await self._unit.run(TenantScope.platform_wide(str(actor.subject_id)), [act])
        f: PlatformFigures = got["figures"]
        checks, refused = f.matched + f.not_matched, f.refused + f.roaming + f.spoof
        reasons_total = sum(n for _, n in got["reasons"].reasons)
        return {
            "from": first.isoformat(), "to": last.isoformat(), "tenant": None if window.tenant is None else str(window.tenant),
            "tiles": {"checks": checks, "verified": f.matched, "spoofs_blocked": f.spoof, "roaming_filtered": f.roaming, "refused": refused, "refused_percent": _share(refused, checks + refused),
                      "tenants_with_checks": f.tenants_with_checks, "latency_p95_ms": f.p95_ms, "latency_avg_ms": f.avg_ms, "target_ms": TARGET_MS},
            "outcome_mix": self._mix(f),
            "reasons": [{"reason": r, "count": n, "share_percent": _share(n, reasons_total)} for r, n in got["reasons"].reasons],
            "busiest": [{"tenant_id": str(r.tenant_id), "name": r.name, "code": r.code, "checks": r.checks, "refused": r.refused, "roaming": r.roaming, "spoof": r.spoof, "latency_p95_ms": r.p95_ms} for r in got["rows"]],
            "tenants": [{"id": str(t.tenant_id), "name": t.name, "code": t.code} for t in got["tenants"]],
            "has_data": checks + refused > 0, "data_to": self._clock.now_utc().isoformat(timespec="seconds"),
        }

    async def series(self, actor: Principal, query: dict[str, Any]) -> dict[str, Any]:
        self._platform(actor)
        window, first, last = self._window(query)
        step = self._step(query, first, last)
        got: list[Any] = []

        async def act(session: Any) -> None:
            got.append(await self._read(session).series(window, step))

        await self._unit.run(TenantScope.platform_wide(str(actor.subject_id)), [act])
        points = [{"at": p.at.isoformat(timespec="minutes"), "checks": p.checks, "avg_ms": p.avg_ms, "p95_ms": p.p95_ms} for p in got[0].points]
        return {"step": step, "from": first.isoformat(), "to": last.isoformat(), "tenant": None if window.tenant is None else str(window.tenant), "target_ms": TARGET_MS, "points": points, "data_to": self._clock.now_utc().isoformat(timespec="seconds")}
