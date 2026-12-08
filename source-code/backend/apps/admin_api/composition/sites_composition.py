"""
@file     apps/admin_api/composition/sites_composition.py
@module   Admin API
@description
  Builds the sites and groups routes of the console.
  In plain words: one unit of work per call; the repository is bound to that call's session; the audit entry names the tenant and the entry, never anything else.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN04-001
@subtask  ST-TEN04-002-BE-03
@contract C-TEN04-01
@owasp   A01 A03 AC-SEC-TEN-11-01
"""
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import APIRouter, Request

from apps.admin_api.routers.sites import build_sites_router
from config.security_settings import SecuritySettings
from libs.audit import AuditChainService, SessionAuditWriter
from libs.common import ClockService, Principal
from libs.database import (
    IdempotencyGuard,
    IdempotencyKeyDatabaseRepository,
    IdempotencyService,
    PerCallRepositoryService,
    UnitOfWorkService,
)
from libs.sites import SiteConsoleService, SiteDatabaseRepository


class SitesComposition:
    """
    @class SitesComposition
    @story US-TEN04-001
    @subtask ST-TEN04-002-BE-03
    @contract C-TEN04-01
    @owasp A01 A03 AC-SEC-TEN-11-01
    In plain words: `routers()` gives the sites router built from the settings and the session factory.
    @dependencies SiteConsoleService, IdempotencyGuard, UnitOfWorkService
    Class RTM: US-TEN04-001 | ST-TEN04-002-BE-03 | C-TEN04-01 | A01 A03 AC-SEC-TEN-11-01
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], principal_of: Callable[[Request], Awaitable[Principal]], clock: ClockService | None = None) -> None:
        self._settings, self._factory, self._principal_of, self._clock = settings, factory, principal_of, clock or ClockService()

    def routers(self) -> list[APIRouter]:
        audit = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)
        guard = IdempotencyGuard(IdempotencyService(PerCallRepositoryService(self._factory, IdempotencyKeyDatabaseRepository), self._clock))
        service = SiteConsoleService(UnitOfWorkService(self._factory), SiteDatabaseRepository, audit, self._clock)
        return [build_sites_router(service, self._principal_of, guard)]
