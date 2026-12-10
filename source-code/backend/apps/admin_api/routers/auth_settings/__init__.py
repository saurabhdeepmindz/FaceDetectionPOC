"""
@file     apps/admin_api/routers/auth_settings/__init__.py
@module   Access control
@description  The router of the platform sign-in settings.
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
from apps.admin_api.routers.auth_settings.auth_settings_router import build_auth_settings_router

__all__ = ["build_auth_settings_router"]
