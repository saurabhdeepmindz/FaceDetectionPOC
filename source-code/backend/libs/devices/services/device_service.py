"""
@file     libs/devices/services/device_service.py
@module   Device registry
@description
  What a Tenant Administrator does with devices.
  In plain words: register a device (a pairing code is shown once), rename it, revoke it, ask for a new code for a device that is not paired yet; a Viewer reads the list; every step is audited with who and when.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-003, US-API10-005
@subtask  ST-API10-003-BE-05
@contract C-API10-03
@owasp   A01 A02 A04 A09
"""
import uuid
from collections.abc import Callable
from datetime import timedelta
from typing import Any

from libs.audit import AuditAction
from libs.cache import RateLimitedException
from libs.common import (
    ClockService,
    ForbiddenException,
    InvalidRequestException,
    Principal,
    RoleCode,
    TenantScope,
)
from libs.devices.errors.device_conflict_exception import DeviceConflictException
from libs.devices.errors.device_not_found_exception import DeviceNotFoundException
from libs.devices.policies.device_type_policy import TYPES, DeviceTypePolicy
from libs.devices.policies.pairing_code_policy import CODE_MINUTES, PairingCodePolicy
from libs.devices.repositories.device_store.contract import Device

MAX_DEVICES = 200
REGISTERS_PER_HOUR = 30
LIMIT_RANGE = (1, 100000)


def view(d: Device) -> dict[str, Any]:
    kind = DeviceTypePolicy.find(d.device_type)
    return {
        "id": str(d.device_id), "name": d.name, "type": d.device_type, "type_name": kind.name if kind else d.device_type, "status": d.status,
        "created_by": d.created_by_name or d.created_by, "created_at": d.created_at.isoformat(), "paired_at": None if d.paired_at is None else d.paired_at.isoformat(),
        "last_seen_at": None if d.last_seen_at is None else d.last_seen_at.isoformat(), "key_id": d.key_id, "rate_limit_per_minute": d.rate_limit_per_minute,
        "pairing_expires_at": None if d.pairing_expires_at is None else d.pairing_expires_at.isoformat(),
    }


class DeviceService:
    """
    @class DeviceService
    @story US-API10-003, US-API10-005
    @subtask ST-API10-003-BE-05
    @contract C-API10-03
    @owasp A01 A02 A04 A09
    In plain words: the tenant is always the one of the session; a platform person is 403; a Viewer may only read. The pairing code is returned once and only its hash is kept. A device of another tenant is 404. A revoked device cannot be given a code; a device that is not revoked can be revoked once.
    @dependencies UnitOfWorkService, DeviceStoreRepository, audit writer, ClockService
    Class RTM: US-API10-003 | ST-API10-003-BE-05 | C-API10-03 | A01 A02 A04 A09
    """

    def __init__(self, unit: Any, store: Callable[[Any], Any], audit: Any, clock: ClockService | None = None, evict: Callable[[str], None] | None = None) -> None:
        self._unit, self._store, self._audit, self._clock, self._evict = unit, store, audit, clock or ClockService(), evict
        self._asked: dict[str, list[Any]] = {}

    @staticmethod
    def _tenant(actor: Principal, writer: bool) -> uuid.UUID:
        try:
            role, tenant = int(actor.role), uuid.UUID(str(actor.tenant_id))  # type: ignore[arg-type]
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        allowed = (int(RoleCode.TENANT_ADMIN),) if writer else (int(RoleCode.TENANT_ADMIN), int(RoleCode.VIEWER))
        if role not in allowed:
            raise ForbiddenException("role_not_allowed")
        return tenant

    @staticmethod
    def _id(raw: object) -> uuid.UUID:
        try:
            return raw if isinstance(raw, uuid.UUID) else uuid.UUID(str(raw))
        except ValueError:
            raise DeviceNotFoundException() from None

    def _limit(self, who: str) -> None:
        now = self._clock.now_utc()
        window = [t for t in self._asked.get(who, []) if (now - t).total_seconds() < 3600]
        if len(window) >= REGISTERS_PER_HOUR:
            raise RateLimitedException(retry_after=max(1, 3600 - int((now - window[0]).total_seconds())))
        window.append(now)
        self._asked[who] = window

    async def list(self, actor: Principal) -> dict[str, Any]:
        tenant = self._tenant(actor, writer=False)
        got: list[Device] = []

        async def act(session: Any) -> None:
            got.extend(await self._store(session).list_for_tenant(tenant))

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        return {"items": [view(d) for d in got], "types": [t.as_dict() for t in TYPES], "read_only": int(actor.role) != int(RoleCode.TENANT_ADMIN)}

    async def register(self, actor: Principal, body: dict[str, Any]) -> dict[str, Any]:
        tenant = self._tenant(actor, writer=True)
        name, kind = DeviceTypePolicy.check_name(body.get("name")), DeviceTypePolicy.find(body.get("type"))
        problems = ([("name", "invalid")] if name is None else []) + ([("type", "unknown")] if kind is None else [])
        if problems or name is None or kind is None:
            raise InvalidRequestException(problems)
        self._limit(str(actor.subject_id))
        now = self._clock.now_utc()
        code, expires, device_id = PairingCodePolicy.new_code(), now + timedelta(minutes=CODE_MINUTES), uuid.uuid4()
        made: dict[str, Any] = {}

        async def act(session: Any) -> None:
            store = self._store(session)
            if await store.count(tenant) >= MAX_DEVICES:
                raise DeviceConflictException("The tenant has the most devices allowed. Revoke one that is not used.")
            await store.insert(device_id, tenant, name, kind.key, str(actor.subject_id), PairingCodePolicy.digest(code), expires)
            made["d"] = await store.get(tenant, device_id)

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        await self._record(actor, tenant, device_id, "device_registered", {"name": name, "type": kind.key})
        return {**view(made["d"]), "pairing_code": PairingCodePolicy.show(code), "pairing_expires_at": expires.isoformat()}

    async def rename(self, actor: Principal, device_id: object, name: object) -> dict[str, Any]:
        tenant, did = self._tenant(actor, writer=True), self._id(device_id)
        clean = DeviceTypePolicy.check_name(name)
        if clean is None:
            raise InvalidRequestException([("name", "invalid")])
        made: dict[str, Any] = {}

        async def act(session: Any) -> None:
            store = self._store(session)
            before = await store.get(tenant, did)
            if before is None:
                raise DeviceNotFoundException()
            await store.rename(tenant, did, clean)
            made["old"], made["d"] = before.name, await store.get(tenant, did)

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        await self._record(actor, tenant, did, "device_renamed", {"old": made["old"], "new": clean})
        return view(made["d"])

    async def revoke(self, actor: Principal, device_id: object) -> dict[str, Any]:
        tenant, did = self._tenant(actor, writer=True), self._id(device_id)
        made: dict[str, Any] = {}

        async def act(session: Any) -> None:
            store = self._store(session)
            before = await store.get(tenant, did)
            if before is None:
                raise DeviceNotFoundException()
            if not await store.revoke(tenant, did, self._clock.now_utc()):
                raise DeviceConflictException("That device is already revoked.")
            made["key"], made["d"] = before.key_id, await store.get(tenant, did)

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        await self._record(actor, tenant, did, "device_revoked", {"key_forgotten": self._forget(made.get("key"))})
        return view(made["d"])

    async def set_limit(self, actor: Principal, device_id: object, limit: object) -> dict[str, Any]:
        """Sets the requests a minute of one device; None removes it so the tenant's limit counts. The limit of a device never raises the tenant's limit (the lower one counts at the door)."""
        tenant, did = self._tenant(actor, writer=True), self._id(device_id)
        if limit is not None and (isinstance(limit, bool) or not isinstance(limit, int) or not LIMIT_RANGE[0] <= limit <= LIMIT_RANGE[1]):
            raise InvalidRequestException([("limit", "range")])
        made: dict[str, Any] = {}

        async def act(session: Any) -> None:
            store = self._store(session)
            before = await store.get(tenant, did)
            if before is None:
                raise DeviceNotFoundException()
            if before.status == "revoked":
                raise DeviceConflictException("A revoked device cannot be changed.")
            await store.set_limit(tenant, did, limit)
            made["old"], made["d"] = before.rate_limit_per_minute, await store.get(tenant, did)

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        await self._record(actor, tenant, did, "device_limit_changed", {"old": made["old"], "new": limit})
        return view(made["d"])

    async def reissue(self, actor: Principal, device_id: object) -> dict[str, Any]:
        tenant, did = self._tenant(actor, writer=True), self._id(device_id)
        self._limit(str(actor.subject_id))
        code, expires = PairingCodePolicy.new_code(), self._clock.now_utc() + timedelta(minutes=CODE_MINUTES)
        made: dict[str, Any] = {}

        async def act(session: Any) -> None:
            store = self._store(session)
            if await store.get(tenant, did) is None:
                raise DeviceNotFoundException()
            if not await store.new_code(tenant, did, PairingCodePolicy.digest(code), expires):
                raise DeviceConflictException("Only a device that is not paired yet can be given a new code.")
            made["d"] = await store.get(tenant, did)

        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [act])
        await self._record(actor, tenant, did, "pairing_code_reissued", {})
        return {**view(made["d"]), "pairing_code": PairingCodePolicy.show(code), "pairing_expires_at": expires.isoformat()}

    def _forget(self, key_id: str | None) -> bool:
        """Removes the cached identity of the device key at once; False when there was nothing to remove or the cache could not be reached (it then lives at most 60 seconds)."""
        if not key_id or self._evict is None:
            return False
        try:
            self._evict(key_id)
        except Exception:  # noqa: BLE001 - the revoke has happened; the cache entry ends by itself within a minute
            return False
        return True

    async def _record(self, actor: Principal, tenant: uuid.UUID, device_id: uuid.UUID, event: str, details: dict[str, Any]) -> None:
        await self._audit.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(device_id), result="success", tenant_id=tenant, details={"event": event, **details})
