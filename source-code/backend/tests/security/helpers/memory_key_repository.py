"""
@file     tests/security/helpers/memory_key_repository.py
@module   Session and credentials
@description
  A key repository kept in a dictionary, and an audit collector, for tests of KeyService.
  In plain words: the api_keys table in memory; also the lookup the verifier needs.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/helpers/memory_key_repository.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013
@subtask  ST-SEC01-013-BE-03
"""

import uuid
from datetime import datetime

from libs.api_keys.models.api_key_model import ApiKeyModel
from libs.api_keys.repositories.api_key import ApiKeyRepository


class MemoryKeyRepository(ApiKeyRepository):
    def __init__(self) -> None:
        self.rows: dict[str, ApiKeyModel] = {}

    async def get_by_key_id(self, key_id: str) -> ApiKeyModel | None:
        return self.rows.get(key_id)

    async def insert(self, key: ApiKeyModel) -> ApiKeyModel:
        self.rows[key.key_id] = key
        return key

    async def list_for_tenant(self, tenant_id: uuid.UUID, limit: int) -> list[ApiKeyModel]:
        mine = [r for r in self.rows.values() if r.tenant_id == tenant_id]
        return list(reversed(mine))[:limit]

    async def set_status(self, tenant_id: uuid.UUID, key_id: str, status: str, now: datetime) -> bool:
        row = self.rows.get(key_id)
        if row is None or row.tenant_id != tenant_id:
            return False
        row.status = status
        if status == "revoked" and row.revoked_at is None:
            row.revoked_at = now
        return True

    async def find_by_key_id(self, key_id: str) -> dict | None:
        """The `KeyLookupPort` form the verifier reads."""
        row = self.rows.get(key_id)
        if row is None:
            return None
        return {"key_id": row.key_id, "key_hash": row.key_hash, "tenant_id": str(row.tenant_id), "status": row.status, "scopes": row.scopes}


class AuditCollector:
    def __init__(self) -> None:
        self.entries: list[dict] = []

    async def record(self, **entry) -> None:
        self.entries.append(entry)
