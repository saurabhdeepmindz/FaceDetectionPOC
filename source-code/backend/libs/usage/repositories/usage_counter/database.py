"""
@file     libs/usage/repositories/usage_counter/database.py
@module   Platform metering
@description
  Counts chargeable checks in usage_monthly (UsageCounterPort on PostgreSQL).
  In plain words: one upsert adds 1 to the tenant's checks of the current month (UTC). `count=False` (enrolment, until Q-014) adds nothing.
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

BIND = text("SELECT set_config('app.tenant_id', :tenant_id, true)")
UPSERT = text(
    "INSERT INTO usage_monthly (tenant_id, month, checks) VALUES (:tenant_id, :month, 1) "
    "ON CONFLICT (tenant_id, month) DO UPDATE SET checks = usage_monthly.checks + 1"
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

    def __init__(self, session_factory: Callable[[], Any] | None, session: Any = None) -> None:
        self._factory, self._session = session_factory, session

    def with_session(self, session: Any) -> "UsageCounterDatabaseRepository":
        """The same counter on the session of a running unit of work (the tenant is already bound there)."""
        return UsageCounterDatabaseRepository(None, session)

    async def count(self, tenant_id: str, count: bool) -> None:
        if not count:
            return
        values = {"tenant_id": uuid.UUID(tenant_id), "month": datetime.now(UTC).date().replace(day=1)}
        if self._session is not None:
            await self._session.execute(UPSERT, values)
            return
        async with self._factory() as session, session.begin():
            await session.execute(BIND, {"tenant_id": tenant_id})
            await session.execute(UPSERT, values)
