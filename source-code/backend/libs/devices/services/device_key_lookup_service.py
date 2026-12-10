"""
@file     libs/devices/services/device_key_lookup_service.py
@module   Device registry
@description
  Finds a device by the id of its key for the device API.
  In plain words: the same shape as the API key lookup: the hash, the tenant, the status and the scopes; a device may only recognise; each look-up of an active device marks it seen.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-006, US-API10-007
@subtask  ST-API10-006-BE-01
@contract C-API10-06
@owasp   A01 A02 A04 A07
"""
import uuid
from collections.abc import Callable
from datetime import datetime
from typing import Any

from libs.common import ClockService

DEVICE_PREFIX = "fdd_"
DEVICE_SCOPES = ["recognize"]


class DeviceKeyLookup:
    """
    @class DeviceKeyLookup
    @story US-API10-006, US-API10-007
    @subtask ST-API10-006-BE-01
    @contract C-API10-06
    @owasp A01 A02 A04 A07
    In plain words: `find_by_key_id(key_id)` opens one short transaction, declares the key id, reads the one row and marks an active device seen. A revoked or waiting device is returned with its status so the verifier refuses it; its hash is empty.
    @dependencies session factory, DeviceStoreRepository, ClockService
    Class RTM: US-API10-006 | ST-API10-006-BE-01 | C-API10-06 | A01 A02 A04 A07
    """

    def __init__(self, factory: Callable[[], Any], store: Callable[[Any], Any], clock: ClockService | None = None) -> None:
        self._factory, self._store, self._clock = factory, store, clock or ClockService()

    async def find_by_key_id(self, key_id: str) -> dict | None:
        now: datetime = self._clock.now_utc()
        async with self._factory() as session:
            async with session.begin():
                store = self._store(session)
                await store.bind_key(key_id)
                row = await store.find_key(key_id)
                if row is not None and row["status"] == "active":
                    await store.touch(uuid.UUID(row["id"]), key_id, now)
        if row is None:
            return None
        return {"key_hash": row["key_hash"] if row["status"] == "active" else "", "tenant_id": row["tenant_id"], "status": row["status"], "scopes": list(DEVICE_SCOPES)}


class ChainedKeyLookup:
    """
    @class ChainedKeyLookup
    @story US-API10-006
    @subtask ST-API10-006-BE-01
    @contract C-API10-06
    In plain words: a key id that starts with `fdd_` is looked up among devices and every other one among API keys, so the two kinds never mix.
    @dependencies two lookups
    Class RTM: US-API10-006 | ST-API10-006-BE-01 | C-API10-06 | A02
    """

    def __init__(self, api_keys: Any, devices: Any) -> None:
        self._api, self._devices = api_keys, devices

    async def find_by_key_id(self, key_id: str) -> dict | None:
        return await (self._devices if key_id.startswith(DEVICE_PREFIX) else self._api).find_by_key_id(key_id)


class DeviceLimitReader:
    """
    @class DeviceLimitReader
    @story US-API10-008
    @subtask ST-API10-008-BE-02
    @contract C-API10-08
    @owasp A04
    In plain words: `limit_for(key_id)` gives the requests a minute set for a device, or None for an API key, an unknown key or a device without its own limit. An answer is kept for 60 seconds, so a change reaches the door within a minute; the store is read in the same narrow way as the key lookup (the key id is declared for the transaction).
    @dependencies session factory, DeviceStoreRepository, ClockService
    Class RTM: US-API10-008 | ST-API10-008-BE-02 | C-API10-08 | A04
    """

    TTL_SECONDS = 60
    MAX_KEPT = 5000

    def __init__(self, factory: Callable[[], Any], store: Callable[[Any], Any], clock: ClockService | None = None) -> None:
        self._factory, self._store, self._clock = factory, store, clock or ClockService()
        self._kept: dict[str, tuple[datetime, int | None]] = {}

    async def limit_for(self, key_id: str) -> int | None:
        if not key_id.startswith(DEVICE_PREFIX):
            return None
        now = self._clock.now_utc()
        hit = self._kept.get(key_id)
        if hit is not None and (now - hit[0]).total_seconds() < self.TTL_SECONDS:
            return hit[1]
        async with self._factory() as session:
            async with session.begin():
                store = self._store(session)
                await store.bind_key(key_id)
                row = await store.find_key(key_id)
        value = int(row["limit"]) if row is not None and row.get("limit") else None
        if len(self._kept) >= self.MAX_KEPT:
            self._kept.clear()
        self._kept[key_id] = (now, value)
        return value
