"""
@file     libs/tenants/repositories/tenant_limits_reader/database.py
@module   Tenant limits
@description
  DatabaseTenantLimits (TenantLimitsPort on PostgreSQL).
  In plain words: each call reads in one short transaction bound to the tenant, so the values are always the saved ones (a change is in force from the next request).
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-004, US-PLT02-005
@subtask  ST-PLT02-004-BE-01
@owasp   A01 A04
"""
import uuid
from collections.abc import Callable
from datetime import UTC, datetime
from typing import Any

from sqlalchemy import text

from libs.tenants.ports.tenant_limits_port import EffectiveLimits

BIND = text("SELECT set_config('app.tenant_id', :tenant_id, true)")
LIMITS = text("SELECT requests_per_minute, monthly_allowance FROM tenant_limits WHERE tenant_id = :id")
SWITCHES = text("SELECT feature FROM tenant_features WHERE tenant_id = :id AND enabled")
USED = text("SELECT checks FROM usage_monthly WHERE tenant_id = :id AND month = :month")


class DatabaseTenantLimits:
    """
    @class DatabaseTenantLimits
    @story US-PLT02-004, US-PLT02-005
    @subtask ST-PLT02-004-BE-01
    @owasp A01 A04
    In plain words: `describe` gives the EffectiveLimits (None when the tenant has no limits row); `used_this_month` the checks counted in the current UTC month.
    @dependencies async session factory
    Class RTM: US-PLT02-004, US-PLT02-005 | ST-PLT02-004-BE-01 | no contract | A01 A04
    """

    def __init__(self, session_factory: Callable[[], Any], now: Callable[[], datetime] | None = None) -> None:
        self._factory = session_factory
        self._now = now or (lambda: datetime.now(UTC))

    @staticmethod
    def _key(tenant_id: str) -> uuid.UUID | None:
        try:
            return uuid.UUID(str(tenant_id))
        except ValueError:
            return None

    async def describe(self, tenant_id: str) -> EffectiveLimits | None:
        key = self._key(tenant_id)
        if key is None:
            return None
        async with self._factory() as session, session.begin():
            await session.execute(BIND, {"tenant_id": str(key)})
            row = (await session.execute(LIMITS, {"id": key})).first()
            if row is None:
                return None
            on = frozenset(str(r[0]) for r in (await session.execute(SWITCHES, {"id": key})).all())
        return EffectiveLimits(int(row[0]), int(row[1]), on)

    async def used_this_month(self, tenant_id: str) -> int:
        key = self._key(tenant_id)
        if key is None:
            return 0
        month = self._now().astimezone(UTC).date().replace(day=1)
        async with self._factory() as session, session.begin():
            await session.execute(BIND, {"tenant_id": str(key)})
            row = (await session.execute(USED, {"id": key, "month": month})).first()
        return 0 if row is None else int(row[0])
