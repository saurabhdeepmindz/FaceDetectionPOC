"""
@file     libs/devices/services/device_pairing_service.py
@module   Device registry
@description
  A device exchanges its pairing code for its own key.
  In plain words: the call has no session; the code is checked by its hash; a wrong, used or expired code all give the same refusal; the key is returned once; too many tries from one place are slowed down.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-004
@subtask  ST-API10-004-BE-01
@contract C-API10-04
@owasp   A01 A02 A04 A07 A09
"""
from collections.abc import Callable
from typing import Any

from libs.audit import AuditAction
from libs.cache import RateLimitedException
from libs.common import ClockService, InvalidRequestException, TenantScope
from libs.devices.policies.device_type_policy import DeviceTypePolicy
from libs.devices.policies.pairing_code_policy import PairingCodePolicy

TRIES_PER_MINUTE = 10


class DevicePairingService:
    """
    @class DevicePairingService
    @story US-API10-004
    @subtask ST-API10-004-BE-01
    @contract C-API10-04
    @owasp A01 A02 A04 A07 A09
    In plain words: `pair(code, client)` makes the pending device active in one step that only works while the code is unused and in time, so two devices cannot use one code; it returns the device key once. The audit entry names the device, never the code.
    @dependencies UnitOfWorkService, DeviceStoreRepository, audit writer, ClockService
    Class RTM: US-API10-004 | ST-API10-004-BE-01 | C-API10-04 | A02 A04 A07 A09
    """

    def __init__(self, unit: Any, store: Callable[[Any], Any], audit: Any, clock: ClockService | None = None, signing: Any = None) -> None:
        self._unit, self._store, self._audit, self._clock = unit, store, audit, clock or ClockService()
        self._signing = signing  # optional: when given, the answer also holds the signing secret (shown once)
        self._tries: dict[str, list[Any]] = {}

    def _slow_down(self, client: str) -> None:
        now = self._clock.now_utc()
        window = [t for t in self._tries.get(client, []) if (now - t).total_seconds() < 60]
        if len(window) >= TRIES_PER_MINUTE:
            raise RateLimitedException(retry_after=max(1, 60 - int((now - window[0]).total_seconds())))
        window.append(now)
        self._tries[client] = window

    async def pair(self, code: object, client: str) -> dict[str, Any]:
        self._slow_down(client or "unknown")
        clean = PairingCodePolicy.clean(code)
        if clean is None:
            raise InvalidRequestException([("code", "invalid")])
        digest, now = PairingCodePolicy.digest(clean), self._clock.now_utc()
        key_id, raw, key_hash = PairingCodePolicy.new_key()
        made: dict[str, Any] = {}

        async def act(session: Any) -> None:
            store = self._store(session)
            found = await store.find_by_code(digest, now)
            if found is None or not await store.activate(found.device_id, digest, key_id, key_hash, now):
                return
            made["d"] = found

        await self._unit.run(TenantScope.platform_wide("device-pairing"), [act])
        found = made.get("d")
        if found is None:
            raise InvalidRequestException([("code", "invalid")])
        await self._audit.record(actor=None, action=AuditAction.ADMIN_ACTION, target=str(found.device_id), result="success", tenant_id=found.tenant_id, details={"event": "device_paired", "key_id": key_id})
        kind = DeviceTypePolicy.find(found.device_type)
        extra = {} if self._signing is None else {"signing_secret": self._signing.secret_for(key_id)}
        return {**extra, "device_key": raw, "device_id": str(found.device_id), "name": found.name, "type": found.device_type, "profile": None if kind is None else kind.as_dict()}
