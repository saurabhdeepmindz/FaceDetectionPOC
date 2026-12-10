"""
@file     libs/usage/repositories/platform_usage_read/database.py
@module   Platform usage
@description
  PlatformUsageReadDatabaseRepository.
  In plain words: the PostgreSQL version; the platform role reads across tenants.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-003, US-PLT03-004
@subtask  ST-PLT03-003-BE-01
@contract C-PLT03-01, C-PLT03-02
@owasp   A01 A03 AC-SEC-PLT-07-01
"""
import uuid
from datetime import date

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.usage.repositories.platform_usage_read.contract import (
    MonthSums,
    OverviewRow,
    PlatformUsageReadRepository,
    TenantEntry,
)

TENANTS = text("SELECT id, name, short_code, status FROM tenants ORDER BY lower(name), short_code")
SUMS = text(
    "SELECT tenant_id, sum(checks), sum(matched), sum(not_matched), sum(rejected), sum(spoof), sum(photos) "
    "FROM usage_monthly WHERE month >= :a AND month <= :b GROUP BY tenant_id"
)

OVERVIEW = text(
    "SELECT t.id, t.name, t.short_code, t.status, COALESCE(m.checks, 0), l.monthly_allowance "
    "FROM tenants t LEFT JOIN usage_monthly m ON m.tenant_id = t.id AND m.month = :m "
    "LEFT JOIN tenant_limits l ON l.tenant_id = t.id ORDER BY lower(t.name), t.short_code"
)


class PlatformUsageReadDatabaseRepository(PlatformUsageReadRepository):
    """
    @class PlatformUsageReadDatabaseRepository
    @story US-PLT03-003
    @subtask ST-PLT03-003-BE-01
    In plain words: two reads, the tenant list and the monthly sums.
    @dependencies AsyncSession
    Class RTM: US-PLT03-003 | ST-PLT03-003-BE-01 | C-PLT03-01 | A01
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def tenants(self) -> list[TenantEntry]:
        rows = (await self._session.execute(TENANTS)).all()
        return [TenantEntry(r[0] if isinstance(r[0], uuid.UUID) else uuid.UUID(str(r[0])), str(r[1]), str(r[2]), str(r[3])) for r in rows]

    async def sums(self, first_month: date, last_month: date) -> dict[uuid.UUID, MonthSums]:
        rows = (await self._session.execute(SUMS, {"a": first_month, "b": last_month})).all()
        return {(r[0] if isinstance(r[0], uuid.UUID) else uuid.UUID(str(r[0]))): MonthSums(*(int(v or 0) for v in r[1:])) for r in rows}

    async def overview_rows(self, month: date) -> list[OverviewRow]:
        rows = (await self._session.execute(OVERVIEW, {"m": month})).all()
        return [OverviewRow(r[0] if isinstance(r[0], uuid.UUID) else uuid.UUID(str(r[0])), str(r[1]), str(r[2]), str(r[3]), int(r[4] or 0), None if r[5] is None else int(r[5])) for r in rows]
