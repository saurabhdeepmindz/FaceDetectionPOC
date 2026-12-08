"""
@file     libs/database/repositories/idempotency_key/contract.py
@module   Input handling
@description
  Contract of the idempotency key store.
  In plain words: what the idempotency service may ask of the table; the database code is in database.py only.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/repositories/idempotency_key/contract.py
@lld-synced v0.1
@status   built
@story    US-SEC01-010
@subtask  ST-SEC01-010-BE-02
"""
import uuid
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any

from libs.database.models.idempotency_key_model import IdempotencyKeyModel


class IdempotencyKeyRepository(ABC):
    """
    @class IdempotencyKeyRepository
    @story US-SEC01-010
    @subtask ST-SEC01-010-BE-02
    In plain words: the contract of the idempotency_keys table; the key is always read with its tenant.
    @dependencies IdempotencyKeyModel
    Class RTM: US-SEC01-010 | ST-SEC01-010-BE-02 | no contract
    """

    @abstractmethod
    async def get(self, tenant_id: uuid.UUID, key: str) -> IdempotencyKeyModel | None:
        """Find the row of this tenant and key."""

    @abstractmethod
    async def insert_if_absent(self, tenant_id: uuid.UUID, key: str, request_hash: str, expires_at: datetime) -> bool:
        """Store a new in_progress row; False when the tenant already has this key (nothing changes)."""

    @abstractmethod
    async def finish(self, tenant_id: uuid.UUID, key: str, response: dict[str, Any]) -> bool:
        """Mark an in_progress row done and keep its result; False when there is no in_progress row."""

    @abstractmethod
    async def release(self, tenant_id: uuid.UUID, key: str) -> bool:
        """Free an in_progress key after a failure so a retry can run; a finished row is kept."""

    @abstractmethod
    async def purge_expired(self, before: datetime) -> int:
        """Delete the rows that expired before `before`; returns how many."""
