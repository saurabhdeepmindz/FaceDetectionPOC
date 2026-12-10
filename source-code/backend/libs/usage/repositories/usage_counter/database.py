"""
@file     libs/usage/repositories/usage_counter/database.py
@module   Platform metering
@description
  Counts chargeable checks in usage_monthly (UsageCounterPort on PostgreSQL).
  In plain words: one check (and its photos) is added to the tenant's IST day and month in one transaction. `count=False` (enrolment, a refused or failed call) adds nothing.
  `with_session(session)` joins the transaction of a unit of work, so the log row and the count stay or go together.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none (item 3 wiring; change-list item 91)
@lld-synced v0.1
@status   built
@story    US-API01-010
@subtask  ST-API01-010-BE-04
"""
import uuid
from collections.abc import Callable
from datetime import UTC, datetime
from typing import Any

from sqlalchemy import text

from libs.usage.services.ist_day_service import IstDayService

BIND = text("SELECT set_config('app.tenant_id', :tenant_id, true)")
UPSERT = text(
    "INSERT INTO usage_monthly (tenant_id, month, checks, photos) VALUES (:tenant_id, :month, :c, :photos) "
    "ON CONFLICT (tenant_id, month) DO UPDATE SET checks = usage_monthly.checks + :c, photos = usage_monthly.photos + :photos"
)
UPSERT_MATCHED = text(
    "INSERT INTO usage_monthly (tenant_id, month, checks, photos, matched) VALUES (:tenant_id, :month, :c, :photos, 1) "
    "ON CONFLICT (tenant_id, month) DO UPDATE SET checks = usage_monthly.checks + :c, photos = usage_monthly.photos + :photos, matched = usage_monthly.matched + 1"
)
UPSERT_NOT_MATCHED = text(
    "INSERT INTO usage_monthly (tenant_id, month, checks, photos, not_matched) VALUES (:tenant_id, :month, :c, :photos, 1) "
    "ON CONFLICT (tenant_id, month) DO UPDATE SET checks = usage_monthly.checks + :c, photos = usage_monthly.photos + :photos, not_matched = usage_monthly.not_matched + 1"
)
UPSERT_REFUSED = text(
    "INSERT INTO usage_monthly (tenant_id, month, checks, photos, rejected) VALUES (:tenant_id, :month, :c, :photos, 1) "
    "ON CONFLICT (tenant_id, month) DO UPDATE SET checks = usage_monthly.checks + :c, photos = usage_monthly.photos + :photos, rejected = usage_monthly.rejected + 1"
)
UPSERT_SPOOF = text(
    "INSERT INTO usage_monthly (tenant_id, month, checks, photos, spoof) VALUES (:tenant_id, :month, :c, :photos, 1) "
    "ON CONFLICT (tenant_id, month) DO UPDATE SET checks = usage_monthly.checks + :c, photos = usage_monthly.photos + :photos, spoof = usage_monthly.spoof + 1"
)
BY_KIND = {"matched": UPSERT_MATCHED, "not_matched": UPSERT_NOT_MATCHED, "refused": UPSERT_REFUSED, "spoof": UPSERT_SPOOF}
UPSERT_DAILY = text(
    "INSERT INTO usage_daily (tenant_id, day, checks, photos) VALUES (:tenant_id, :day, 1, :photos) "
    "ON CONFLICT (tenant_id, day) DO UPDATE SET checks = usage_daily.checks + 1, photos = usage_daily.photos + :photos"
)


class UsageCounterDatabaseRepository:
    """
    @class UsageCounterDatabaseRepository
    @story US-API01-010
    @subtask ST-API01-010-BE-04
    In plain words: `count(tenant_id, count)` adds one check to this month when `count` is true.
    @dependencies async session factory
    Class RTM: US-API01-010 | ST-API01-010-BE-04 | no contract
    """

    def __init__(self, session_factory: Callable[[], Any] | None, session: Any = None, now: Callable[[], datetime] | None = None) -> None:
        self._factory, self._session = session_factory, session
        self._now = now or (lambda: datetime.now(UTC))

    def with_session(self, session: Any) -> "UsageCounterDatabaseRepository":
        """The same counter on the session of a running unit of work (the tenant is already bound there)."""
        return UsageCounterDatabaseRepository(None, session, self._now)

    async def count(self, tenant_id: str, count: bool, photos: int = 0, kind: str | None = None) -> None:
        """
        Adds one check and `photos` photos to the IST day and to its month, in the same transaction, when `count` is true.
        `kind` (matched, not_matched, refused, spoof) adds one to that outcome column of the month, counted or not; nothing else is written for an uncounted call.
        """
        if not count and kind is None:
            return
        statement = UPSERT if kind is None else BY_KIND.get(kind)
        if statement is None:
            raise ValueError("unknown usage kind")
        day = IstDayService.day_of(self._now())
        shown = {"tenant_id": uuid.UUID(tenant_id), "photos": max(0, int(photos)) if count else 0}
        monthly, daily = {**shown, "month": IstDayService.month_start(day), "c": 1 if count else 0}, {**shown, "day": day}

        async def write(session: Any) -> None:
            await session.execute(statement, monthly)
            if count:
                await session.execute(UPSERT_DAILY, daily)

        if self._session is not None:
            await write(self._session)
            return
        async with self._factory() as session, session.begin():
            await session.execute(BIND, {"tenant_id": tenant_id})
            await write(session)
