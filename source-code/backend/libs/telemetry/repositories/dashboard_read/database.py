"""
@file     libs/telemetry/repositories/dashboard_read/database.py
@module   Tenant dashboard
@description
  The PostgreSQL dashboard read: bound parameters only; the step is chosen from two fixed statements.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-003, US-TEN01-004, US-TEN01-005, US-TEN01-007
@subtask  ST-TEN01-003-BE-01
@contract C-TEN01-03, C-TEN01-04, C-TEN01-05
@owasp   A01 A03 A04 A09 AC-SEC-TEN-03-01
"""
from typing import Any

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.common import ROAMING_CODES
from libs.telemetry.repositories.dashboard_read.contract import (
    DashboardReadRepository,
    Extras,
    Figures,
    Gate,
    Point,
    ReasonCount,
    Series,
    Window,
)

_ROAMING = "(" + ", ".join(f"'{r}'" for r in ROAMING_CODES) + ")"
FIGURES = text(
    "SELECT count(*) FILTER (WHERE outcome = 'matched'), count(*) FILTER (WHERE outcome = 'not_matched'), "
    "count(*) FILTER (WHERE outcome = 'refused' AND upper(coalesce(reason_code, '')) NOT LIKE '%SPOOF%'), "
    "count(*) FILTER (WHERE outcome = 'refused' AND upper(coalesce(reason_code, '')) LIKE '%SPOOF%'), "
    "percentile_cont(0.95) WITHIN GROUP (ORDER BY (timings_ms->>'total')::float), avg((timings_ms->>'total')::float), "
    f"count(*) FILTER (WHERE outcome = 'refused' AND coalesce(reason_code, '') IN {_ROAMING}) "
    "FROM check_log WHERE occurred_at >= :start AND occurred_at < :end AND is_test = false AND call IN ('verify', 'identify') AND (CAST(:gate AS text) IS NULL OR group_id = :gate)"
)
REASONS = text(
    "SELECT coalesce(reason_code, 'UNKNOWN'), count(*) "
    "FROM check_log WHERE occurred_at >= :start AND occurred_at < :end AND is_test = false AND call IN ('verify', 'identify') AND (CAST(:gate AS text) IS NULL OR group_id = :gate) "
    "AND outcome = 'refused' GROUP BY 1 ORDER BY 2 DESC, 1 LIMIT :limit"
)
_WHERE = "FROM check_log WHERE occurred_at >= :start AND occurred_at < :end AND is_test = false AND call IN ('verify', 'identify') AND (CAST(:gate AS text) IS NULL OR group_id = :gate)"
SPOOFS = text("SELECT coalesce(reason_code, 'UNKNOWN'), count(*) " + _WHERE + " AND outcome = 'refused' AND upper(coalesce(reason_code, '')) LIKE '%SPOOF%' GROUP BY 1 ORDER BY 2 DESC, 1")
BUSIEST = text("SELECT date_trunc('minute', occurred_at AT TIME ZONE 'Asia/Kolkata') AS bucket, count(*) " + _WHERE + " GROUP BY 1 ORDER BY 2 DESC, 1 LIMIT 1")
ERRORS = text("SELECT count(*) " + _WHERE + " AND outcome = 'error'")
SERIES_HOUR = text(
    "SELECT date_trunc('hour', occurred_at AT TIME ZONE 'Asia/Kolkata') AS bucket, "
    "count(*) FILTER (WHERE outcome IN ('matched', 'not_matched')), avg((timings_ms->>'total')::float), "
    "percentile_cont(0.95) WITHIN GROUP (ORDER BY (timings_ms->>'total')::float) "
    "FROM check_log WHERE occurred_at >= :start AND occurred_at < :end AND is_test = false AND call IN ('verify', 'identify') AND (CAST(:gate AS text) IS NULL OR group_id = :gate) GROUP BY 1 ORDER BY 1"
)
SERIES_DAY = text(
    "SELECT date_trunc('day', occurred_at AT TIME ZONE 'Asia/Kolkata') AS bucket, "
    "count(*) FILTER (WHERE outcome IN ('matched', 'not_matched')), avg((timings_ms->>'total')::float), "
    "percentile_cont(0.95) WITHIN GROUP (ORDER BY (timings_ms->>'total')::float) "
    "FROM check_log WHERE occurred_at >= :start AND occurred_at < :end AND is_test = false AND call IN ('verify', 'identify') AND (CAST(:gate AS text) IS NULL OR group_id = :gate) GROUP BY 1 ORDER BY 1"
)
SERIES = {"hour": SERIES_HOUR, "day": SERIES_DAY}
GATES = text("SELECT site_id, name FROM sites WHERE state = 'active' ORDER BY name_key, site_id")
ENROLLED = text("SELECT count(*) FROM employees WHERE is_active = true")
HAS = text("SELECT EXISTS (SELECT 1 FROM check_log WHERE is_test = false AND call IN ('verify', 'identify'))")


def _args(w: Window) -> dict[str, Any]:
    return {"start": w.start, "end": w.end, "gate": w.gate}


def _num(v: Any) -> float | None:
    return None if v is None else round(float(v), 1)


class DashboardReadDatabaseRepository(DashboardReadRepository):
    """
    @class DashboardReadDatabaseRepository
    @story US-TEN01-003, US-TEN01-004
    @subtask ST-TEN01-003-BE-03
    In plain words: five reads over the check log and the groups of the tenant.
    @dependencies AsyncSession
    Class RTM: US-TEN01-003 | ST-TEN01-003-BE-03 | C-TEN01-03 | A01 A03
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def figures(self, window: Window) -> Figures:
        r = (await self._session.execute(FIGURES, _args(window))).one()
        return Figures(int(r[0] or 0), int(r[1] or 0), int(r[2] or 0), int(r[3] or 0), _num(r[4]), _num(r[5]), int(r[6] or 0))

    async def reasons(self, window: Window, limit: int) -> list[ReasonCount]:
        rows = (await self._session.execute(REASONS, {**_args(window), "limit": limit})).all()
        return [ReasonCount(str(r[0]), int(r[1])) for r in rows]

    async def extras(self, window: Window) -> Extras:
        args = _args(window)
        spoofs = (await self._session.execute(SPOOFS, args)).all()
        busiest = (await self._session.execute(BUSIEST, args)).first()
        errors = (await self._session.execute(ERRORS, args)).scalar()
        return Extras([ReasonCount(str(r[0]), int(r[1])) for r in spoofs], busiest[0] if busiest else None, int(busiest[1]) if busiest else 0, int(errors or 0))

    async def series(self, window: Window, step: str) -> Series:
        rows = (await self._session.execute(SERIES["hour" if step == "hour" else "day"], _args(window))).all()
        return Series(step, [Point(r[0], int(r[1] or 0), _num(r[2]), _num(r[3])) for r in rows])

    async def gates(self) -> list[Gate]:
        return [Gate(str(r[0]), str(r[1])) for r in (await self._session.execute(GATES)).all()]

    async def enrolled(self) -> int:
        return int((await self._session.execute(ENROLLED)).scalar() or 0)

    async def has_data(self) -> bool:
        return bool((await self._session.execute(HAS)).scalar())
