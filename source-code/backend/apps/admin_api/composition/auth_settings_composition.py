"""
@file     apps/admin_api/composition/auth_settings_composition.py
@module   Access control
@description
  Builds the platform sign-in settings router.
  In plain words: `routers()` gives the router; the settings are kept in the database and every change is audited.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-005
@subtask  ST-LGN01-005-BE-05
@contract C-LGN01-05
@owasp   A01 A03 A05
"""
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import APIRouter, Request

from apps.admin_api.routers.auth_settings import build_auth_settings_router
from config.security_settings import SecuritySettings
from libs.accounts import AuthSettingsAdminService, AuthSettingsDatabaseRepository, AuthSettingsService
from libs.audit import AuditChainService, SessionAuditWriter
from libs.common import ClockService, Principal
from libs.database import PerCallRepositoryService


class AuthSettingsComposition:
    """
    @class AuthSettingsComposition
    @story US-LGN01-005
    @subtask ST-LGN01-005-BE-05
    @contract C-LGN01-05
    In plain words: `routers()` gives the sign-in settings router.
    @dependencies AuthSettingsAdminService
    Class RTM: US-LGN01-005 | ST-LGN01-005-BE-05 | C-LGN01-05 | no owasp
    """

    def __init__(self, settings: SecuritySettings, factory: Callable[[], Any], principal_of: Callable[[Request], Awaitable[Principal]], clock: ClockService | None = None) -> None:
        self._settings, self._factory, self._principal_of, self._clock = settings, factory, principal_of, clock or ClockService()

    def routers(self) -> list[APIRouter]:
        audit = SessionAuditWriter(self._factory, AuditChainService(self._settings), self._clock)
        store = PerCallRepositoryService(self._factory, AuthSettingsDatabaseRepository)
        return [build_auth_settings_router(AuthSettingsAdminService(AuthSettingsService(store, audit)), self._principal_of)]
