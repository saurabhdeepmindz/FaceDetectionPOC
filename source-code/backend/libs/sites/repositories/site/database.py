"""
@file     libs/sites/repositories/site/database.py
@module   Sites and groups
@description
  The PostgreSQL version of the sites store.
  In plain words: the employee counts come from one grouped read of the employees table, so no other library is imported; a name that raced another save is a 409 duplicate.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN04-001, US-TEN04-002, US-TEN04-003, US-TEN04-004
@subtask  ST-TEN04-001-BE-02
@contract C-TEN04-01
@owasp   A01 A03 AC-SEC-TEN-11-01
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import column, func, select, table, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from libs.common import ConflictException
from libs.sites.models.site_model import SiteModel
from libs.sites.repositories.site.contract import SiteRepository

M = SiteModel
EMPLOYEES = table("employees", column("tenant_id"), column("group_id"))


class SiteDatabaseRepository(SiteRepository):
    """
    @class SiteDatabaseRepository
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-02
    In plain words: the PostgreSQL version of the sites store.
    @dependencies SiteModel, SiteRepository
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-02 | C-TEN04-01
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def list_for_tenant(self, tenant_id: uuid.UUID, state: str | None, limit: int) -> list[tuple[SiteModel, int]]:
        stmt = select(M).where(M.tenant_id == tenant_id).order_by(M.name_key, M.site_id).limit(limit)
        if state is not None:
            stmt = stmt.where(M.state == state)
        rows = list((await self._session.execute(stmt)).scalars())
        counts_stmt = select(EMPLOYEES.c.group_id, func.count()).where(EMPLOYEES.c.tenant_id == tenant_id).group_by(EMPLOYEES.c.group_id)
        counts = {g: int(n) for g, n in (await self._session.execute(counts_stmt)).all()}
        return [(r, counts.get(r.site_id, 0)) for r in rows]

    async def count_for_tenant(self, tenant_id: uuid.UUID) -> int:
        return int((await self._session.execute(select(func.count()).select_from(M).where(M.tenant_id == tenant_id))).scalar_one())

    async def find(self, tenant_id: uuid.UUID, site_id: str) -> SiteModel | None:
        return (await self._session.execute(select(M).where(M.tenant_id == tenant_id, M.site_id == site_id))).scalar_one_or_none()

    async def find_by_name_key(self, tenant_id: uuid.UUID, name_key: str) -> SiteModel | None:
        return (await self._session.execute(select(M).where(M.tenant_id == tenant_id, M.name_key == name_key))).scalar_one_or_none()

    async def insert(self, site: SiteModel) -> SiteModel:
        self._session.add(site)
        try:
            await self._session.flush()
        except IntegrityError:
            raise ConflictException("duplicate_name") from None
        return site

    async def set_name(self, tenant_id: uuid.UUID, site_id: str, name: str, name_key: str, now: datetime) -> bool:
        stmt = update(M).where(M.tenant_id == tenant_id, M.site_id == site_id).values(name=name, name_key=name_key, updated_at=now)
        try:
            result: Any = await self._session.execute(stmt)
        except IntegrityError:
            raise ConflictException("duplicate_name") from None
        return result.rowcount == 1

    async def set_state(self, tenant_id: uuid.UUID, site_id: str, state: str, now: datetime) -> bool:
        result: Any = await self._session.execute(update(M).where(M.tenant_id == tenant_id, M.site_id == site_id).values(state=state, updated_at=now))
        return result.rowcount == 1
