"""
@file     libs/tenants/repositories/allowance/database.py
@module   Tenant limits
@description
  AllowanceRepository (PostgreSQL).
  In plain words: plain selects and one insert that ignores a flag that is already there.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-008
@subtask  ST-PLT02-008-BE-02
"""
import uuid
from datetime import date

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.tenants.repositories.allowance.contract import AllowanceRepository, DueTenant

CANDIDATES = text(
    "SELECT t.id, u.checks, l.monthly_allowance FROM tenants t "
    "JOIN tenant_limits l ON l.tenant_id = t.id "
    "JOIN usage_monthly u ON u.tenant_id = t.id AND u.month = :month "
    "LEFT JOIN allowance_warnings w ON w.tenant_id = t.id AND w.month = :month "
    "WHERE t.status = 'active' AND w.tenant_id IS NULL ORDER BY t.id"
)
RAISE = text("INSERT INTO allowance_warnings (tenant_id, month) VALUES (:id, :month) ON CONFLICT (tenant_id, month) DO NOTHING")
USED = text("SELECT checks FROM usage_monthly WHERE tenant_id = :id AND month = :month")
RAISED = text("SELECT 1 FROM allowance_warnings WHERE tenant_id = :id AND month = :month")


class AllowanceDatabaseRepository(AllowanceRepository):
    """
    @class AllowanceDatabaseRepository
    @story US-PLT02-008
    @subtask ST-PLT02-008-BE-02
    In plain words: the PostgreSQL version; it runs with the platform role (the job reads every tenant).
    @dependencies AsyncSession
    Class RTM: US-PLT02-008 | ST-PLT02-008-BE-02 | no contract
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def candidates(self, month: date) -> list[DueTenant]:
        rows = (await self._session.execute(CANDIDATES, {"month": month})).all()
        return [DueTenant(r[0] if isinstance(r[0], uuid.UUID) else uuid.UUID(str(r[0])), int(r[1]), int(r[2])) for r in rows]

    async def raise_flag(self, tenant_id: uuid.UUID, month: date) -> bool:
        return bool((await self._session.execute(RAISE, {"id": tenant_id, "month": month})).rowcount)

    async def used(self, tenant_id: uuid.UUID, month: date) -> int:
        row = (await self._session.execute(USED, {"id": tenant_id, "month": month})).first()
        return 0 if row is None else int(row[0])

    async def is_raised(self, tenant_id: uuid.UUID, month: date) -> bool:
        return (await self._session.execute(RAISED, {"id": tenant_id, "month": month})).first() is not None
