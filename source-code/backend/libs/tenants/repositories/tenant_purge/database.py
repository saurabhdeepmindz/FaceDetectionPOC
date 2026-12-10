"""
@file     libs/tenants/repositories/tenant_purge/database.py
@module   Tenant lifecycle
@description
  The database form of the tenant purge repository.
  In plain words: reads the due tenants and calls the one database function that does the deleting.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-015
@subtask  ST-PLT01-015-BE-02
@contract C-PLT01-15
@owasp   A01 A04
"""
import uuid
from datetime import datetime

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.tenants.repositories.tenant_purge.contract import TenantPurgeRepository

DUE = text("SELECT id FROM tenants WHERE status = 'offboarded' AND usage_retain_until IS NOT NULL AND usage_retain_until <= :now AND purged_at IS NULL ORDER BY usage_retain_until")
PURGE = text("SELECT purge_offboarded_tenant(:tenant)")


class TenantPurgeDatabaseRepository(TenantPurgeRepository):
    """
    @class TenantPurgeDatabaseRepository
    @story US-PLT01-015
    @subtask ST-PLT01-015-BE-02
    @contract C-PLT01-15
    @owasp A01 A04
    In plain words: no table is deleted from here; the function `purge_offboarded_tenant` (migration 0035) re-checks that the tenant is due and does all the deleting in one transaction.
    @dependencies AsyncSession
    Class RTM: US-PLT01-015 | ST-PLT01-015-BE-02 | C-PLT01-15 | A01 A04
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def due(self, now: datetime) -> list[uuid.UUID]:
        return [uuid.UUID(str(r[0])) for r in (await self._session.execute(DUE, {"now": now})).all()]

    async def purge(self, tenant_id: uuid.UUID) -> int:
        return int((await self._session.execute(PURGE, {"tenant": str(tenant_id)})).scalar_one())
