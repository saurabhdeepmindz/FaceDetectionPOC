"""
@file     libs/devices/repositories/device_store/database.py
@module   Device registry
@description
  The PostgreSQL device store.
  In plain words: one literal statement for each method; the hash of a code or a key is the only secret kept.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-003, US-API10-004
@subtask  ST-API10-003-BE-04
@contract C-API10-03, C-API10-04
@owasp   A01 A03
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.devices.repositories.device_store.contract import Device, DeviceStoreRepository

INSERT = text(
    "INSERT INTO devices (id, tenant_id, name, device_type, status, created_by, pairing_hash, pairing_expires_at) "
    "VALUES (:id, :t, :name, :type, 'pending', :by, :h, :exp)"
)
COUNT = text("SELECT count(*) FROM devices WHERE tenant_id = :t")
LIST = text(
    "SELECT d.id, d.tenant_id, d.name, d.device_type, d.status, d.created_by, u.username, d.created_at, d.paired_at, d.last_seen_at, d.key_id, d.pairing_expires_at, d.rate_limit_per_minute "
    "FROM devices d LEFT JOIN admin_users u ON CAST(u.id AS text) = d.created_by WHERE d.tenant_id = :t ORDER BY d.created_at DESC, d.id"
)
GET = text(
    "SELECT d.id, d.tenant_id, d.name, d.device_type, d.status, d.created_by, u.username, d.created_at, d.paired_at, d.last_seen_at, d.key_id, d.pairing_expires_at, d.rate_limit_per_minute "
    "FROM devices d LEFT JOIN admin_users u ON CAST(u.id AS text) = d.created_by WHERE d.tenant_id = :t AND d.id = :id"
)
SET_LIMIT = text("UPDATE devices SET rate_limit_per_minute = :n WHERE tenant_id = :t AND id = :id")
RENAME = text("UPDATE devices SET name = :name WHERE tenant_id = :t AND id = :id")
REVOKE = text(
    "UPDATE devices SET status = 'revoked', revoked_at = :now, pairing_hash = NULL, pairing_expires_at = NULL, key_hash = NULL "
    "WHERE tenant_id = :t AND id = :id AND status <> 'revoked'"
)
NEW_CODE = text("UPDATE devices SET pairing_hash = :h, pairing_expires_at = :exp WHERE tenant_id = :t AND id = :id AND status = 'pending'")
FIND = text(
    "SELECT d.id, d.tenant_id, d.name, d.device_type, d.status, d.created_by, NULL, d.created_at, d.paired_at, d.last_seen_at, d.key_id, d.pairing_expires_at, d.rate_limit_per_minute "
    "FROM devices d WHERE d.pairing_hash = :h AND d.status = 'pending' AND d.pairing_expires_at > :now"
)
ACTIVATE = text(
    "UPDATE devices SET status = 'active', paired_at = :now, key_id = :kid, key_hash = :kh, pairing_hash = NULL, pairing_expires_at = NULL "
    "WHERE id = :id AND status = 'pending' AND pairing_hash = :h AND pairing_expires_at > :now"
)
BIND = text("SELECT set_config('app.device_key_id', :k, true)")
FIND_KEY = text("SELECT id, tenant_id, status, key_hash, rate_limit_per_minute FROM devices WHERE key_id = :k")
TOUCH = text("UPDATE devices SET last_seen_at = :now WHERE id = :id AND key_id = :k AND status = 'active'")


def _device(r: Any) -> Device:
    return Device(r[0], r[1], str(r[2]), str(r[3]), str(r[4]), str(r[5]), r[6], r[7], r[8], r[9], r[10], r[11], r[12])


class DeviceStoreDatabaseRepository(DeviceStoreRepository):
    """
    @class DeviceStoreDatabaseRepository
    @story US-API10-003, US-API10-004
    @subtask ST-API10-003-BE-04
    In plain words: the statements above, one method each; `activate` and `revoke` change a row only if it is still in the state they expect.
    @dependencies AsyncSession
    Class RTM: US-API10-003 | ST-API10-003-BE-04 | C-API10-03 | A01 A03
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def insert(self, device_id: uuid.UUID, tenant_id: uuid.UUID, name: str, device_type: str, created_by: str, pairing_hash: str, expires: datetime) -> None:
        await self._session.execute(INSERT, {"id": device_id, "t": tenant_id, "name": name, "type": device_type, "by": created_by, "h": pairing_hash, "exp": expires})

    async def count(self, tenant_id: uuid.UUID) -> int:
        return int((await self._session.execute(COUNT, {"t": tenant_id})).scalar_one())

    async def list_for_tenant(self, tenant_id: uuid.UUID) -> list[Device]:
        return [_device(r) for r in (await self._session.execute(LIST, {"t": tenant_id})).all()]

    async def get(self, tenant_id: uuid.UUID, device_id: uuid.UUID) -> Device | None:
        row = (await self._session.execute(GET, {"t": tenant_id, "id": device_id})).first()
        return None if row is None else _device(row)

    async def rename(self, tenant_id: uuid.UUID, device_id: uuid.UUID, name: str) -> bool:
        return bool((await self._session.execute(RENAME, {"t": tenant_id, "id": device_id, "name": name})).rowcount)

    async def set_limit(self, tenant_id: uuid.UUID, device_id: uuid.UUID, limit: int | None) -> bool:
        return bool((await self._session.execute(SET_LIMIT, {"t": tenant_id, "id": device_id, "n": limit})).rowcount)

    async def revoke(self, tenant_id: uuid.UUID, device_id: uuid.UUID, now: datetime) -> bool:
        return bool((await self._session.execute(REVOKE, {"t": tenant_id, "id": device_id, "now": now})).rowcount)

    async def new_code(self, tenant_id: uuid.UUID, device_id: uuid.UUID, pairing_hash: str, expires: datetime) -> bool:
        return bool((await self._session.execute(NEW_CODE, {"t": tenant_id, "id": device_id, "h": pairing_hash, "exp": expires})).rowcount)

    async def find_by_code(self, pairing_hash: str, now: datetime) -> Device | None:
        row = (await self._session.execute(FIND, {"h": pairing_hash, "now": now})).first()
        return None if row is None else _device(row)

    async def bind_key(self, key_id: str) -> None:
        await self._session.execute(BIND, {"k": key_id})

    async def find_key(self, key_id: str) -> dict[str, str] | None:
        row = (await self._session.execute(FIND_KEY, {"k": key_id})).first()
        return None if row is None else {"id": str(row[0]), "tenant_id": str(row[1]), "status": str(row[2]), "key_hash": str(row[3] or ""), "limit": "" if row[4] is None else str(row[4])}

    async def touch(self, device_id: uuid.UUID, key_id: str, now: datetime) -> None:
        await self._session.execute(TOUCH, {"id": device_id, "k": key_id, "now": now})

    async def activate(self, device_id: uuid.UUID, pairing_hash: str, key_id: str, key_hash: str, now: datetime) -> bool:
        return bool((await self._session.execute(ACTIVATE, {"id": device_id, "h": pairing_hash, "kid": key_id, "kh": key_hash, "now": now})).rowcount)
