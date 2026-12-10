"""
@file     apps/admin_api/composition/logs_composition.py
@module   Audit log
@description
  LogsComposition.
  In plain words: joins the check log service to the audit writer and the database and gives the logs router.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN07-002, US-TEN07-004
@subtask  ST-TEN07-002-BE-14
@contract C-TEN07-01, C-TEN07-03
"""
import uuid
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import APIRouter, Request

from apps.admin_api.routers.monitoring import build_logs_router
from config.security_settings import SecuritySettings
from libs.audit import (
    AuditAction,
    AuditChainService,
    CheckLogQueryService,
    CheckLogReadDatabaseRepository,
    PolicyChangeQueryService,
    PolicyChangeReadDatabaseRepository,
    SessionAuditWriter,
)
from libs.common import ClockService, Principal
from libs.database import UnitOfWorkService
from libs.parameters import ParameterReaderService, ParameterStoreDatabaseRepository


class LogsComposition:
    """
    @class LogsComposition
    @story US-TEN07-002, US-TEN07-004
    @subtask ST-TEN07-002-BE-14
    @contract C-TEN07-01, C-TEN07-03
    In plain words: `routers()` gives the logs router.
    @dependencies CheckLogQueryService, UnitOfWorkService, SessionAuditWriter
    Class RTM: US-TEN07-002 | ST-TEN07-002-BE-14 | C-TEN07-01 | no owasp
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], principal_of: Callable[[Request], Awaitable[Principal]], clock: ClockService | None = None) -> None:
        self._settings, self._factory, self._principal_of, self._clock = settings, factory, principal_of, clock or ClockService()

    def routers(self) -> list[APIRouter]:
        writer = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)

        async def audit(actor: Principal, tenant: uuid.UUID, event: str, details: dict[str, Any]) -> None:
            await writer.record(actor=actor.subject_id, action=AuditAction.ADMIN_ACTION, target=str(tenant), result="success", tenant_id=tenant, details={"event": event, **details})

        reader = ParameterReaderService(UnitOfWorkService(self._factory), ParameterStoreDatabaseRepository)
        service = CheckLogQueryService(UnitOfWorkService(self._factory), CheckLogReadDatabaseRepository, audit, self._clock, export_rows_of=lambda tenant: reader.value_for(tenant, "export_row_limit"))
        changes = PolicyChangeQueryService(UnitOfWorkService(self._factory), PolicyChangeReadDatabaseRepository, self._clock)
        return [build_logs_router(service, self._principal_of, changes)]
