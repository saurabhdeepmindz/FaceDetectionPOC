"""
@file     libs/api_keys/repositories/api_key/contract.py
@module   Session and credentials
@description
  Contract of the API key store.
  In plain words: what the key services may ask of the api_keys table; the database code is in database.py only.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/api_keys/repositories/api_key/contract.py
@lld-synced v0.1
@status   built
@story    US-SEC01-013
@subtask  ST-SEC01-013-BE-02
"""
import uuid
from abc import ABC, abstractmethod
from datetime import datetime

from libs.api_keys.models.api_key_model import ApiKeyModel


class ApiKeyRepository(ABC):
    """
    @class ApiKeyRepository
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-02
    In plain words: the contract of the api_keys table; a key is found by its public part only.
    @dependencies ApiKeyModel
    Class RTM: US-SEC01-013 | ST-SEC01-013-BE-02 | no contract
    """

    @abstractmethod
    async def get_by_key_id(self, key_id: str) -> ApiKeyModel | None:
        """Find a key row by its public id (the verifier does not know the tenant yet)."""

    @abstractmethod
    async def insert(self, key: ApiKeyModel) -> ApiKeyModel:
        """Store a new key row (hash only)."""

    @abstractmethod
    async def list_for_tenant(self, tenant_id: uuid.UUID, limit: int) -> list[ApiKeyModel]:
        """The keys of one tenant, newest first, at most `limit`; never the other tenants' keys."""

    @abstractmethod
    async def set_status(self, tenant_id: uuid.UUID, key_id: str, status: str, now: datetime) -> bool:
        """Change the status of a key of this tenant; False when there is no such key. Revoking sets `revoked_at` once."""
