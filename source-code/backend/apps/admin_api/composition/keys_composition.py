"""
@file     apps/admin_api/composition/keys_composition.py
@module   Admin API
@description
  Builds the API key routes of the console.
  In plain words: one unit of work per call; the key service is bound to that call's session; the audit entry names the tenant and holds no key.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN05-001
@subtask  ST-TEN05-001-BE-03
@contract C-TEN05-01
@owasp   A01 A02 AC-SEC-TEN-05-01
"""
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import APIRouter, Request

from apps.admin_api.routers.keys import build_keys_router
from config.security_settings import SecuritySettings
from libs.api_keys import ApiKeyDatabaseRepository, KeyConsoleService, KeyService, KeyStatusPolicy
from libs.audit import AuditChainService, SessionAuditWriter
from libs.cache import KeyCacheService
from libs.common import ClockService, Principal, SecureTokenService
from libs.database import UnitOfWorkService


class KeysComposition:
    """
    @class KeysComposition
    @story US-TEN05-001
    @subtask ST-TEN05-001-BE-03
    @contract C-TEN05-01
    @owasp A01 A02 AC-SEC-TEN-05-01
    In plain words: `routers()` gives the key router built from the settings and the session factory.
    @dependencies KeyConsoleService, KeyService, UnitOfWorkService
    Class RTM: US-TEN05-001 | ST-TEN05-001-BE-03 | C-TEN05-01 | A01 A02 AC-SEC-TEN-05-01
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], principal_of: Callable[[Request], Awaitable[Principal]], cache: Any,
                 clock: ClockService | None = None) -> None:
        self._settings, self._factory, self._principal_of, self._cache, self._clock = settings, factory, principal_of, cache, clock or ClockService()

    def routers(self) -> list[APIRouter]:
        audit = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)
        status, tokens, key_cache = KeyStatusPolicy(), SecureTokenService(), KeyCacheService(self._cache)

        def bound(session: Any) -> tuple[Any, KeyService]:
            repo = ApiKeyDatabaseRepository(session)
            return repo, KeyService(repo, status, key_cache, audit, tokens, self._clock)

        return [build_keys_router(KeyConsoleService(UnitOfWorkService(self._factory), bound), self._principal_of)]
