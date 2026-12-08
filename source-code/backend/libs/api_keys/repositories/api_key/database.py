"""
@file     libs/api_keys/repositories/api_key/database.py
@module   Session and credentials
@description
  PostgreSQL version of the API key store.
  In plain words: reads and writes the api_keys table with bound values; a status change always names the tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/api_keys/repositories/api_key/database.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013
@subtask  ST-SEC01-013-BE-02
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from libs.api_keys.models.api_key_model import REVOKED, ApiKeyModel
from libs.api_keys.repositories.api_key.contract import ApiKeyRepository

M = ApiKeyModel


class ApiKeyDatabaseRepository(ApiKeyRepository):
    """
    @class ApiKeyDatabaseRepository
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-02
    In plain words: the PostgreSQL version of the API key store.
    @dependencies ApiKeyModel, ApiKeyRepository
    Class RTM: US-SEC01-013 | ST-SEC01-013-BE-02 | no contract
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_key_id(self, key_id: str) -> ApiKeyModel | None:
        return (await self._session.execute(select(M).where(M.key_id == key_id))).scalar_one_or_none()

    async def insert(self, key: ApiKeyModel) -> ApiKeyModel:
        self._session.add(key)
        await self._session.flush()
        return key

    async def list_for_tenant(self, tenant_id: uuid.UUID, limit: int) -> list[ApiKeyModel]:
        stmt = select(M).where(M.tenant_id == tenant_id).order_by(M.created_at.desc(), M.key_id).limit(limit)
        return list((await self._session.execute(stmt)).scalars())

    async def set_status(self, tenant_id: uuid.UUID, key_id: str, status: str, now: datetime) -> bool:
        values: dict[str, Any] = {"status": status}
        if status == REVOKED:
            values["revoked_at"] = func.coalesce(M.revoked_at, now)
        stmt = update(M).where(M.tenant_id == tenant_id, M.key_id == key_id).values(**values)
        result: Any = await self._session.execute(stmt)
        return result.rowcount == 1


class DatabaseKeyLookup:
    """
    @class DatabaseKeyLookup
    @story US-SEC01-001
    @subtask ST-SEC01-013-BE-04
    In plain words: KeyLookupPort on the api_keys table; `find_by_key_id` opens a short session and returns the hash, tenant, status and scopes, or None.
    @dependencies async session factory, ApiKeyModel
    Class RTM: US-SEC01-001 | ST-SEC01-013-BE-04 | no contract
    """

    def __init__(self, session_factory) -> None:
        self._factory = session_factory

    async def find_by_key_id(self, key_id: str) -> dict | None:
        async with self._factory() as session:
            row = await ApiKeyDatabaseRepository(session).get_by_key_id(key_id)
        if row is None:
            return None
        return {"key_hash": row.key_hash, "tenant_id": str(row.tenant_id), "status": row.status, "scopes": list(row.scopes or [])}
