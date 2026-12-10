"""
@file     apps/admin_api/composition/usage_composition.py
@module   Tenant usage
@description
  Builds the usage router from the settings and the session factory.
  In plain words: the export audit entry holds the tenant and the dates only.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN08-001, US-TEN08-002
@subtask  ST-TEN08-001-BE-06
@contract C-TEN08-01, C-TEN08-02
@owasp   A01 A04 AC-SEC-TEN-15-01
"""
import uuid
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import APIRouter, Request

from apps.admin_api.routers.usage import build_overview_router, build_usage_router
from config.security_settings import SecuritySettings
from libs.audit import AuditAction, AuditChainService, SessionAuditWriter
from libs.common import ClockService, Principal
from libs.database import UnitOfWorkService
from libs.usage import (
    PlatformOverviewService,
    PlatformUsageReadDatabaseRepository,
    PlatformUsageService,
    UsageQueryService,
    UsageReadDatabaseRepository,
)


class UsageComposition:
    """
    @class UsageComposition
    @story US-TEN08-001, US-TEN08-002
    @subtask ST-TEN08-001-BE-06
    @contract C-TEN08-01, C-TEN08-02
    In plain words: `routers()` gives the usage router.
    @dependencies UsageQueryService, UnitOfWorkService, SessionAuditWriter
    Class RTM: US-TEN08-001, US-TEN08-002 | ST-TEN08-001-BE-06 | C-TEN08-01, C-TEN08-02 | no owasp
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], principal_of: Callable[[Request], Awaitable[Principal]], clock: ClockService | None = None) -> None:
        self._settings, self._factory, self._principal_of, self._clock = settings, factory, principal_of, clock or ClockService()

    def routers(self) -> list[APIRouter]:
        writer = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)

        async def audit(actor: Principal, tenant: uuid.UUID, event: str, details: dict[str, Any]) -> None:
            await writer.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(tenant), result="success", tenant_id=tenant, details={"event": event, **details})

        async def platform_audit(actor: Principal, event: str, details: dict[str, Any]) -> None:
            await writer.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target="platform-usage", result="success", tenant_id=None, details={"event": event, **details})

        unit = UnitOfWorkService(self._factory)
        service = UsageQueryService(unit, UsageReadDatabaseRepository, audit, self._clock)
        platform = PlatformUsageService(unit, PlatformUsageReadDatabaseRepository, platform_audit, self._clock)
        overview = PlatformOverviewService(unit, PlatformUsageReadDatabaseRepository, self._clock)
        return [build_usage_router(service, self._principal_of, platform), build_overview_router(overview, self._principal_of)]
