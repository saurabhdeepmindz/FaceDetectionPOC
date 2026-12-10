"""
@file     apps/admin_api/schemas/auth_settings/__init__.py
@module   Access control
@description  The request bodies of the sign-in settings routes.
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
from apps.admin_api.schemas.auth_settings.auth_settings_schema import AuthSettingsChangeSchema

__all__ = ["AuthSettingsChangeSchema"]
