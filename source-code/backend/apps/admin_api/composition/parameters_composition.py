"""
@file     apps/admin_api/composition/parameters_composition.py
@module   Tenant parameters
@description
  Builds the parameter services and their router.
  In plain words: `routers()` gives the parameters router; `reader()` gives the one reader of the value in force for the other parts of the system.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-001, US-PLT05-007
@subtask  ST-PLT05-001-BE-07
@contract C-PLT05-01
@owasp   A01
"""
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import APIRouter, Request

from apps.admin_api.routers.parameters import build_parameters_router
from config.security_settings import SecuritySettings
from libs.audit import AuditChainService, SessionAuditWriter
from libs.common import ClockService, Principal
from libs.database import UnitOfWorkService
from libs.parameters import (
    ParameterDecisionService,
    ParameterExpiryJobService,
    ParameterHistoryService,
    ParameterReaderService,
    ParameterRequestService,
    ParameterStoreDatabaseRepository,
)


class ParametersComposition:
    """
    @class ParametersComposition
    @story US-PLT05-001, US-PLT05-007
    @subtask ST-PLT05-001-BE-07
    @contract C-PLT05-01
    In plain words: one audit writer and one unit of work for the three services and the reader.
    @dependencies ParameterRequestService, ParameterDecisionService, ParameterHistoryService, ParameterReaderService
    Class RTM: US-PLT05-001 | ST-PLT05-001-BE-07 | C-PLT05-01 | no owasp
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], principal_of: Callable[[Request], Awaitable[Principal]], clock: ClockService | None = None) -> None:
        self._settings, self._factory, self._principal_of, self._clock = settings, factory, principal_of, clock or ClockService()

    def reader(self) -> ParameterReaderService:
        return ParameterReaderService(UnitOfWorkService(self._factory), ParameterStoreDatabaseRepository)

    def expiry_job(self) -> ParameterExpiryJobService:
        """The hourly job that expires requests waiting more than 14 days, to run beside the API."""
        audit = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)
        return ParameterExpiryJobService(ParameterDecisionService(UnitOfWorkService(self._factory), ParameterStoreDatabaseRepository, audit, self._clock))

    def routers(self) -> list[APIRouter]:
        audit = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)
        unit = UnitOfWorkService(self._factory)
        store = ParameterStoreDatabaseRepository
        return [build_parameters_router(ParameterRequestService(unit, store, audit, self._clock), ParameterDecisionService(unit, store, audit, self._clock), ParameterHistoryService(unit, store, audit, self._clock), self._principal_of)]
