"""
@file     apps/admin_api/composition/devices_composition.py
@module   Device registry
@description
  Builds the device registry for the admin API.
  In plain words: one audit writer and one unit of work for the two services.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-003
@subtask  ST-API10-003-BE-08
@contract C-API10-03
@owasp   A01
"""
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import APIRouter, Request

from apps.admin_api.routers.devices import build_devices_router
from config.security_settings import SecuritySettings
from libs.audit import AuditChainService, SessionAuditWriter
from libs.cache import KeyCacheService
from libs.common import ClockService, Principal
from libs.database import UnitOfWorkService
from libs.devices import DevicePairingService, DeviceService, DeviceSigningService, DeviceStoreDatabaseRepository


class DevicesComposition:
    """
    @class DevicesComposition
    @story US-API10-003
    @subtask ST-API10-003-BE-08
    @contract C-API10-03
    In plain words: `routers()` gives the device router.
    @dependencies DeviceService, DevicePairingService
    Class RTM: US-API10-003 | ST-API10-003-BE-08 | C-API10-03 | no owasp
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], principal_of: Callable[[Request], Awaitable[Principal]], cache: Any = None, clock: ClockService | None = None) -> None:
        self._settings, self._factory, self._principal_of, self._cache, self._clock = settings, factory, principal_of, cache, clock or ClockService()

    def routers(self) -> list[APIRouter]:
        audit = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)
        unit = UnitOfWorkService(self._factory)
        store = DeviceStoreDatabaseRepository
        key = self._settings.audit_hmac_key
        signing = None if key is None else DeviceSigningService(key.get_secret_value().encode("utf-8"), None, self._clock)  # only the secret is made here; the checking happens on the device API
        return [build_devices_router(DeviceService(unit, store, audit, self._clock, None if self._cache is None else KeyCacheService(self._cache).evict), DevicePairingService(unit, store, audit, self._clock, signing), self._principal_of)]
