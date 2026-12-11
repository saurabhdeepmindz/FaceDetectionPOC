"""
@file     libs/telemetry/repositories/platform_dashboard_read/database.py
@module   Platform dashboard
@description
  PlatformDashboardReadDatabaseRepository.
  In plain words: the PostgreSQL version; the platform role reads the check log of every tenant, and only counts and times leave the database.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-020, US-PLT03-021
@subtask  ST-PLT03-020-BE-03
@contract C-PLT03-20
@owasp   A01 A03 A04 AC-SEC-PLT-02-01
"""
import uuid
from typing import Any

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.telemetry.repositories.dashboard_read.contract import Point, Series
from libs.telemetry.repositories.platform_dashboard_read.contract import (
    ROAMING_REASONS,
    PlatformDashboardReadRepository,
    PlatformExtras,
    PlatformFigures,
    PlatformWindow,
    TenantChoice,
    TenantFigures,
)

_ROAMING = "(" + ", ".join(f"'{r}'" for r in ROAMING_REASONS) + ")"
_SPOOF = "upper(coalesce(reason_code, '')) LIKE '%SPOOF%'"
_WHERE = "FROM check_log WHERE occurred_at >= :start AND occurred_at < :end AND is_test = false AND call IN ('verify', 'identify') AND (CAST(:tenant AS text) IS NULL OR tenant_id::text = CAST(:tenant AS text))"
FIGURES = text(
    "SELECT count(*) FILTER (WHERE outcome = 'matched'), count(*) FILTER (WHERE outcome = 'not_matched'), "
    f"count(*) FILTER (WHERE outcome = 'refused' AND NOT {_SPOOF} AND coalesce(reason_code, '') NOT IN {_ROAMING}), "
    f"count(*) FILTER (WHERE outcome = 'refused' AND coalesce(reason_code, '') IN {_ROAMING}), "
    f"count(*) FILTER (WHERE outcome = 'refused' AND {_SPOOF}), "
    "percentile_cont(0.95) WITHIN GROUP (ORDER BY (timings_ms->>'total')::float), avg((timings_ms->>'total')::float), count(DISTINCT tenant_id) " + _WHERE
)
REASONS = text("SELECT coalesce(reason_code, 'UNKNOWN'), count(*) " + _WHERE + " AND outcome = 'refused' GROUP BY 1 ORDER BY 2 DESC, 1 LIMIT :limit")
_SERIES = (
    "SELECT date_trunc('{unit}', occurred_at AT TIME ZONE 'Asia/Kolkata') AS bucket, count(*) FILTER (WHERE outcome IN ('matched', 'not_matched')), "
    "avg((timings_ms->>'total')::float), percentile_cont(0.95) WITHIN GROUP (ORDER BY (timings_ms->>'total')::float) " + _WHERE + " GROUP BY 1 ORDER BY 1"
)
SERIES = {"hour": text(_SERIES.format(unit="hour")), "day": text(_SERIES.format(unit="day"))}
TENANT_ROWS = text(
    "SELECT t.id, t.name, t.short_code, "
    "count(*) FILTER (WHERE c.outcome IN ('matched', 'not_matched')) AS checks, "
    f"count(*) FILTER (WHERE c.outcome = 'refused' AND NOT {_SPOOF.replace('reason_code', 'c.reason_code')} AND coalesce(c.reason_code, '') NOT IN {_ROAMING}), "
    f"count(*) FILTER (WHERE c.outcome = 'refused' AND coalesce(c.reason_code, '') IN {_ROAMING}), "
    f"count(*) FILTER (WHERE c.outcome = 'refused' AND {_SPOOF.replace('reason_code', 'c.reason_code')}), "
    "percentile_cont(0.95) WITHIN GROUP (ORDER BY (c.timings_ms->>'total')::float) "
    "FROM check_log c JOIN tenants t ON t.id = c.tenant_id "
    "WHERE c.occurred_at >= :start AND c.occurred_at < :end AND c.is_test = false AND c.call IN ('verify', 'identify') "
    "AND (CAST(:tenant AS text) IS NULL OR c.tenant_id::text = CAST(:tenant AS text)) "
    "GROUP BY t.id, t.name, t.short_code ORDER BY 4 DESC, lower(t.name), t.short_code LIMIT :limit"
)
TENANTS = text("SELECT id, name, short_code FROM tenants ORDER BY lower(name), short_code")


def _args(w: PlatformWindow) -> dict[str, Any]:
    return {"start": w.start, "end": w.end, "tenant": None if w.tenant is None else str(w.tenant)}


def _num(v: Any) -> float | None:
    return None if v is None else round(float(v), 1)


def _id(v: Any) -> uuid.UUID:
    return v if isinstance(v, uuid.UUID) else uuid.UUID(str(v))


class PlatformDashboardReadDatabaseRepository(PlatformDashboardReadRepository):
    """
    @class PlatformDashboardReadDatabaseRepository
    @story US-PLT03-020, US-PLT03-021
    @subtask ST-PLT03-020-BE-03
    In plain words: five reads over the check log of all tenants; they select counts, times, reason codes and tenant names, never a person.
    @dependencies AsyncSession
    Class RTM: US-PLT03-020 | ST-PLT03-020-BE-03 | C-PLT03-20 | A01 A03 A04
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def figures(self, window: PlatformWindow) -> PlatformFigures:
        r = (await self._session.execute(FIGURES, _args(window))).one()
        return PlatformFigures(int(r[0] or 0), int(r[1] or 0), int(r[2] or 0), int(r[3] or 0), int(r[4] or 0), _num(r[5]), _num(r[6]), int(r[7] or 0))

    async def series(self, window: PlatformWindow, step: str) -> Series:
        rows = (await self._session.execute(SERIES["hour" if step == "hour" else "day"], _args(window))).all()
        return Series(step, [Point(r[0], int(r[1] or 0), _num(r[2]), _num(r[3])) for r in rows])

    async def reasons(self, window: PlatformWindow, limit: int) -> PlatformExtras:
        rows = (await self._session.execute(REASONS, {**_args(window), "limit": limit})).all()
        return PlatformExtras([(str(r[0]), int(r[1])) for r in rows])

    async def tenant_rows(self, window: PlatformWindow, limit: int) -> list[TenantFigures]:
        rows = (await self._session.execute(TENANT_ROWS, {**_args(window), "limit": limit})).all()
        return [TenantFigures(_id(r[0]), str(r[1]), str(r[2]), int(r[3] or 0), int(r[4] or 0), int(r[5] or 0), int(r[6] or 0), _num(r[7])) for r in rows]

    async def tenants(self) -> list[TenantChoice]:
        return [TenantChoice(_id(r[0]), str(r[1]), str(r[2])) for r in (await self._session.execute(TENANTS)).all()]
