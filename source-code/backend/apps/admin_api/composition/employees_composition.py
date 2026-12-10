"""
@file     apps/admin_api/composition/employees_composition.py
@module   Admin API
@description
  Builds the employee routes of the console.
  In plain words: one unit of work per call; the repository is bound to that call's session; the audit entry names the tenant and the employee id and the changed field names, never a name or a detail.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN02-001
@subtask  ST-TEN02-002-BE-03
@contract C-TEN02-01
@owasp   A01 A03 AC-SEC-TEN-09-04
"""
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import APIRouter, Request

from apps.admin_api.routers.employees import build_employees_router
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
from libs.employees import (
    EmployeeConsoleDatabaseRepository,
    EmployeeConsoleService,
    EmployeeErasureDatabaseRepository,
    EmployeeErasureService,
    EmployeePhotoService,
)


class EmployeesComposition:
    """
    @class EmployeesComposition
    @story US-TEN02-001
    @subtask ST-TEN02-002-BE-03
    @contract C-TEN02-01
    @owasp A01 A03 AC-SEC-TEN-09-04
    In plain words: `routers()` gives the employee router built from the settings and the session factory.
    @dependencies EmployeeConsoleService, UnitOfWorkService
    Class RTM: US-TEN02-001 | ST-TEN02-002-BE-03 | C-TEN02-01 | A01 A03 AC-SEC-TEN-09-04
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], principal_of: Callable[[Request], Awaitable[Principal]], clock: ClockService | None = None,
                 pipeline_of: Callable[[], Any] | None = None) -> None:
        self._settings, self._factory, self._principal_of, self._clock = settings, factory, principal_of, clock or ClockService()
        self._pipeline_of = pipeline_of or (lambda: None)

    def routers(self) -> list[APIRouter]:
        audit = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)
        unit = UnitOfWorkService(self._factory)
        guard = IdempotencyGuard(IdempotencyService(PerCallRepositoryService(self._factory, IdempotencyKeyDatabaseRepository), self._clock))
        photos = EmployeePhotoService(unit, EmployeeConsoleDatabaseRepository, self._pipeline_of, audit)
        return [build_employees_router(EmployeeConsoleService(unit, EmployeeConsoleDatabaseRepository, audit), self._principal_of, photos, guard,
                                     EmployeeErasureService(unit, EmployeeErasureDatabaseRepository, audit))]
