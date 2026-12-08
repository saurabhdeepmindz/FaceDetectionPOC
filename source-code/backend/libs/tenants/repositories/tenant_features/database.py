"""
@file     libs/tenants/repositories/tenant_features/database.py
@module   Tenant limits
@description
  TenantFeaturesRepository (PostgreSQL).
  In plain words: one select, and one upsert for each switch.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-001, US-PLT02-003
@subtask  ST-PLT02-001-BE-06
"""
import uuid

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.tenants.enums.feature_enum import Feature
from libs.tenants.repositories.tenant_features.contract import TenantFeaturesRepository

SELECT = text("SELECT feature, enabled FROM tenant_features WHERE tenant_id = :id")
UPSERT = text(
    "INSERT INTO tenant_features (tenant_id, feature, enabled) VALUES (:id, :feature, :enabled) "
    "ON CONFLICT (tenant_id, feature) DO UPDATE SET enabled = :enabled, updated_at = CURRENT_TIMESTAMP"
)


class TenantFeaturesDatabaseRepository(TenantFeaturesRepository):
    """
    @class TenantFeaturesDatabaseRepository
    @story US-PLT02-001, US-PLT02-003
    @subtask ST-PLT02-001-BE-06
    In plain words: the PostgreSQL version.
    @dependencies AsyncSession
    Class RTM: US-PLT02-001, US-PLT02-003 | ST-PLT02-001-BE-06 | no contract
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def switches(self, tenant_id: uuid.UUID) -> dict[str, bool]:
        found = {str(r[0]): bool(r[1]) for r in (await self._session.execute(SELECT, {"id": tenant_id})).all()}
        return {f.value: found.get(f.value, False) for f in Feature}

    async def set_many(self, tenant_id: uuid.UUID, switches: dict[str, bool]) -> None:
        for feature, enabled in switches.items():
            await self._session.execute(UPSERT, {"id": tenant_id, "feature": feature, "enabled": bool(enabled)})
