"""
@file     libs/accounts/repositories/auth_settings/__init__.py
@module   Access control
@description  The door of the platform sign-in settings store.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-005
@subtask  ST-LGN01-005-BE-03
@contract C-LGN01-05
@owasp   A05 A07
"""
from libs.accounts.repositories.auth_settings.contract import AuthSettingsRepository
from libs.accounts.repositories.auth_settings.database import AuthSettingsDatabaseRepository

__all__ = ["AuthSettingsDatabaseRepository", "AuthSettingsRepository"]
