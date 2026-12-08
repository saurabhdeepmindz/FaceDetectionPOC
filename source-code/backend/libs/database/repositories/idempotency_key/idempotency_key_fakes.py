"""
@file     libs/database/repositories/idempotency_key/idempotency_key_fakes.py
@module   Input handling
@description
  In-memory idempotency store for tests.
  In plain words: the same contract as the PostgreSQL store, held in a dictionary; tests move the clock by hand.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/repositories/idempotency_key/idempotency_key_fakes.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-01
"""
import uuid
from datetime import datetime
from typing import Any

from libs.database.models.idempotency_key_model import DONE, IN_PROGRESS, IdempotencyKeyModel
from libs.database.repositories.idempotency_key.contract import IdempotencyKeyRepository


class InMemoryIdempotencyRepository(IdempotencyKeyRepository):
    """
    @class InMemoryIdempotencyRepository
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-01
    In plain words: a dictionary that follows IdempotencyKeyRepository; one row for each tenant and key.
    @dependencies IdempotencyKeyModel
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-01 | no contract
    """

    def __init__(self) -> None:
        self.rows: dict[tuple[uuid.UUID, str], IdempotencyKeyModel] = {}

    async def get(self, tenant_id: uuid.UUID, key: str) -> IdempotencyKeyModel | None:
        return self.rows.get((tenant_id, key))

    async def insert_if_absent(self, tenant_id: uuid.UUID, key: str, request_hash: str, expires_at: datetime) -> bool:
        if (tenant_id, key) in self.rows:
            return False
        self.rows[(tenant_id, key)] = IdempotencyKeyModel(
            tenant_id=tenant_id, key=key, request_hash=request_hash, status=IN_PROGRESS, expires_at=expires_at, response_json=None)
        return True

    async def finish(self, tenant_id: uuid.UUID, key: str, response: dict[str, Any]) -> bool:
        row = self.rows.get((tenant_id, key))
        if row is None or row.status != IN_PROGRESS:
            return False
        row.status, row.response_json = DONE, response
        return True

    async def release(self, tenant_id: uuid.UUID, key: str) -> bool:
        row = self.rows.get((tenant_id, key))
        if row is None or row.status != IN_PROGRESS:
            return False
        del self.rows[(tenant_id, key)]
        return True

    async def purge_expired(self, before: datetime) -> int:
        gone = [k for k, row in self.rows.items() if row.expires_at < before]
        for k in gone:
            del self.rows[k]
        return len(gone)
