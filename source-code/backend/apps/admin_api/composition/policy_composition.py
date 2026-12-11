"""
@file     apps/admin_api/composition/policy_composition.py
@module   Match policy
@description
  PolicyComposition.
  In plain words: joins the policy service to the audit writer and the database and gives the policy router.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-001, US-TEN06-002
@subtask  ST-TEN06-001-BE-11
@contract C-TEN06-01, C-TEN06-02
"""
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import APIRouter, Request

from apps.admin_api.routers.workspace import build_policy_router
from config.security_settings import SecuritySettings
from libs.audit import AuditChainService, SessionAuditWriter
from libs.common import ClockService, Principal
from libs.database import UnitOfWorkService
from libs.policy import GroupGateLimitDatabaseRepository, GroupGateLimitService, PolicyService, PolicyValueDatabaseRepository


class PolicyComposition:
    """
    @class PolicyComposition
    @story US-TEN06-001, US-TEN06-002
    @subtask ST-TEN06-001-BE-11
    @contract C-TEN06-01, C-TEN06-02
    In plain words: `routers()` gives the policy router.
    @dependencies PolicyService, UnitOfWorkService, SessionAuditWriter
    Class RTM: US-TEN06-001 | ST-TEN06-001-BE-11 | C-TEN06-01 | no owasp
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], principal_of: Callable[[Request], Awaitable[Principal]], clock: ClockService | None = None) -> None:
        self._settings, self._factory, self._principal_of, self._clock = settings, factory, principal_of, clock or ClockService()

    def routers(self) -> list[APIRouter]:
        audit = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)
        service = PolicyService(UnitOfWorkService(self._factory), PolicyValueDatabaseRepository, audit, self._clock)
        groups = GroupGateLimitService(UnitOfWorkService(self._factory), GroupGateLimitDatabaseRepository, audit, self._clock)
        return [build_policy_router(service, self._principal_of, groups)]
