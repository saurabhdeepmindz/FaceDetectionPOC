"""
@file     libs/usage/repositories/usage_read/database.py
@module   Tenant usage
@description
  UsageReadRepository (PostgreSQL).
  In plain words: three small selects.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-03
@contract C-TEN08-01
"""
import uuid
from datetime import date

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.usage.repositories.usage_read.contract import UsageReadRepository

ALLOWANCE = text("SELECT monthly_allowance FROM tenant_limits WHERE tenant_id = :t")
MONTH = text("SELECT checks, photos FROM usage_monthly WHERE tenant_id = :t AND month = :m")
DAYS = text("SELECT day, checks, photos FROM usage_daily WHERE tenant_id = :t AND day >= :a AND day <= :b")


class UsageReadDatabaseRepository(UsageReadRepository):
    """
    @class UsageReadDatabaseRepository
    @story US-TEN08-001
    @subtask ST-TEN08-001-BE-03
    In plain words: the PostgreSQL version.
    @dependencies AsyncSession
    Class RTM: US-TEN08-001 | ST-TEN08-001-BE-03 | no contract
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def allowance(self, tenant_id: uuid.UUID) -> int | None:
        row = (await self._session.execute(ALLOWANCE, {"t": tenant_id})).first()
        return None if row is None else int(row[0])

    async def month_totals(self, tenant_id: uuid.UUID, month: date) -> tuple[int, int] | None:
        row = (await self._session.execute(MONTH, {"t": tenant_id, "m": month})).first()
        return None if row is None else (int(row[0]), int(row[1]))

    async def days(self, tenant_id: uuid.UUID, start: date, end: date) -> dict[date, tuple[int, int]]:
        rows = (await self._session.execute(DAYS, {"t": tenant_id, "a": start, "b": end})).all()
        return {r[0]: (int(r[1]), int(r[2])) for r in rows}
