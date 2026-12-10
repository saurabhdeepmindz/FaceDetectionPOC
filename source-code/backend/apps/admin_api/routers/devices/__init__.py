"""
@file     apps/admin_api/routers/devices/__init__.py
@module   Device registry
@description
  Door of the device router.
  In plain words: builds the device routes.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-003
@subtask  ST-API10-003-BE-07
@contract C-API10-03
@owasp   A01
"""
from apps.admin_api.routers.devices.devices_router import build_devices_router

__all__ = ["build_devices_router"]
