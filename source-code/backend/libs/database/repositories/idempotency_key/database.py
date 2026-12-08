"""
@file     libs/database/repositories/idempotency_key/database.py
@module   Input handling
@description
  PostgreSQL version of the idempotency key store.
  In plain words: reads and writes the idempotency_keys table with bound values; one insert never overwrites a key.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/repositories/idempotency_key/database.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-02
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import delete, select, update
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession

from libs.database.models.idempotency_key_model import DONE, IN_PROGRESS, IdempotencyKeyModel
from libs.database.repositories.idempotency_key.contract import IdempotencyKeyRepository

M = IdempotencyKeyModel


class IdempotencyKeyDatabaseRepository(IdempotencyKeyRepository):
    """
    @class IdempotencyKeyDatabaseRepository
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-02
    In plain words: the PostgreSQL version of the idempotency key store.
    @dependencies IdempotencyKeyModel, IdempotencyKeyRepository
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-02 | no contract
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get(self, tenant_id: uuid.UUID, key: str) -> IdempotencyKeyModel | None:
        stmt = select(M).where(M.tenant_id == tenant_id, M.key == key)
        return (await self._session.execute(stmt)).scalar_one_or_none()

    async def insert_if_absent(self, tenant_id: uuid.UUID, key: str, request_hash: str, expires_at: datetime) -> bool:
        stmt = (
            pg_insert(M)
            .values(tenant_id=tenant_id, key=key, request_hash=request_hash, status=IN_PROGRESS, expires_at=expires_at)
            .on_conflict_do_nothing(constraint="uq_idempotency_tenant_key")
            .returning(M.id)
        )
        # RETURNING says whether a row was added: an insert reports no usable row count on this driver (found by the whole-stack journey).
        return (await self._session.execute(stmt)).scalar_one_or_none() is not None

    async def finish(self, tenant_id: uuid.UUID, key: str, response: dict[str, Any]) -> bool:
        stmt = (
            update(M)
            .where(M.tenant_id == tenant_id, M.key == key, M.status == IN_PROGRESS)
            .values(status=DONE, response_json=response)
        )
        result: Any = await self._session.execute(stmt)
        return result.rowcount == 1

    async def release(self, tenant_id: uuid.UUID, key: str) -> bool:
        stmt = delete(M).where(M.tenant_id == tenant_id, M.key == key, M.status == IN_PROGRESS)
        result: Any = await self._session.execute(stmt)
        return result.rowcount == 1

    async def purge_expired(self, before: datetime) -> int:
        result: Any = await self._session.execute(delete(M).where(M.expires_at < before))
        return int(result.rowcount)
