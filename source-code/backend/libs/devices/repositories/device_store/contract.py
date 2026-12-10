"""
@file     libs/devices/repositories/device_store/contract.py
@module   Device registry
@description
  The contract of the device store.
  In plain words: a tenant session sees only its own devices (row-level security is the second lock); the pairing steps are conditional so a code works once.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-003, US-API10-004
@subtask  ST-API10-003-BE-03
@contract C-API10-03, C-API10-04
@owasp   A01
"""
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Device:
    """One registered device."""

    device_id: uuid.UUID
    tenant_id: uuid.UUID
    name: str
    device_type: str
    status: str
    created_by: str
    created_by_name: str | None
    created_at: datetime
    paired_at: datetime | None
    last_seen_at: datetime | None
    key_id: str | None
    pairing_expires_at: datetime | None
    rate_limit_per_minute: int | None = None


class DeviceStoreRepository(ABC):
    """
    @class DeviceStoreRepository
    @story US-API10-003, US-API10-004
    @subtask ST-API10-003-BE-03
    In plain words: insert, list, get, count, rename, revoke, re-issue a code, find by the hash of a code, activate.
    @dependencies none
    Class RTM: US-API10-003 | ST-API10-003-BE-03 | C-API10-03 | A01
    """

    @abstractmethod
    async def insert(self, device_id: uuid.UUID, tenant_id: uuid.UUID, name: str, device_type: str, created_by: str, pairing_hash: str, expires: datetime) -> None:
        """Adds a pending device with its pairing code (hash)."""

    @abstractmethod
    async def count(self, tenant_id: uuid.UUID) -> int:
        """How many devices the tenant has (revoked ones included)."""

    @abstractmethod
    async def list_for_tenant(self, tenant_id: uuid.UUID) -> list[Device]:
        """The devices of a tenant, newest first."""

    @abstractmethod
    async def get(self, tenant_id: uuid.UUID, device_id: uuid.UUID) -> Device | None:
        """One device of the tenant, or None."""

    @abstractmethod
    async def rename(self, tenant_id: uuid.UUID, device_id: uuid.UUID, name: str) -> bool:
        """Changes the name; False when there is no such device."""

    @abstractmethod
    async def revoke(self, tenant_id: uuid.UUID, device_id: uuid.UUID, now: datetime) -> bool:
        """Revokes a device that is not revoked and forgets its code and key; False when it was already revoked or is not there."""

    @abstractmethod
    async def set_limit(self, tenant_id: uuid.UUID, device_id: uuid.UUID, limit: int | None) -> bool:
        """Sets the requests a minute of one device (None removes it, so the tenant's limit counts); False when there is no such device."""

    @abstractmethod
    async def new_code(self, tenant_id: uuid.UUID, device_id: uuid.UUID, pairing_hash: str, expires: datetime) -> bool:
        """Replaces the code of a pending device; False when the device is not pending."""

    @abstractmethod
    async def find_by_code(self, pairing_hash: str, now: datetime) -> Device | None:
        """The pending device whose code has this hash and has not run out, whatever the tenant."""

    @abstractmethod
    async def bind_key(self, key_id: str) -> None:
        """Declares, for this transaction only, the key id the server is about to look up."""

    @abstractmethod
    async def find_key(self, key_id: str) -> dict[str, str] | None:
        """The id, tenant, status, key hash and limit (empty text when none) of the device with this key id, or None."""

    @abstractmethod
    async def touch(self, device_id: uuid.UUID, key_id: str, now: datetime) -> None:
        """Sets the last-seen time of an active device."""

    @abstractmethod
    async def activate(self, device_id: uuid.UUID, pairing_hash: str, key_id: str, key_hash: str, now: datetime) -> bool:
        """Makes the pending device active with its key and forgets the code; False when the code was used or ran out in the meantime."""
