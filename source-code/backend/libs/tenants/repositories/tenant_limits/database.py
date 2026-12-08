"""
@file     libs/tenants/repositories/tenant_limits/database.py
@module   Tenant administration
@description
  TenantLimitsRepository (PostgreSQL).
  In plain words: the PostgreSQL version.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/repositories/tenant_limits/database.py
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-05
@contract C-PLT01-02
"""
import uuid

from sqlalchemy import func, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from libs.common import ConflictException
from libs.tenants.models.tenant_limits_model import TenantLimitsModel
from libs.tenants.repositories.tenant_limits.contract import TenantLimitsRepository


class TenantLimitsDatabaseRepository(TenantLimitsRepository):
    """
    @class TenantLimitsDatabaseRepository
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-05
    @contract C-PLT01-02
    In plain words: one insert; the primary key on the tenant closes a second row.
    @dependencies TenantLimitsModel, TenantLimitsRepository
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-05 | C-PLT01-02
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(self, limits: TenantLimitsModel) -> TenantLimitsModel:
        self._session.add(limits)
        try:
            await self._session.flush()
        except IntegrityError as clash:
            raise ConflictException("limits exist already") from clash
        return limits

    async def get(self, tenant_id: uuid.UUID) -> TenantLimitsModel | None:
        return await self._session.get(TenantLimitsModel, tenant_id)

    async def update(self, tenant_id: uuid.UUID, requests_per_minute: int, monthly_allowance: int) -> bool:
        stmt = update(TenantLimitsModel).where(TenantLimitsModel.tenant_id == tenant_id).values(
            requests_per_minute=requests_per_minute, monthly_allowance=monthly_allowance, updated_at=func.now())
        return bool((await self._session.execute(stmt)).rowcount)
