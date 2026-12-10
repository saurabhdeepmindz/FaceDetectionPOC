"""
@file     apps/admin_api/schemas/devices/__init__.py
@module   Device registry
@description
  Door of the device schemas.
  In plain words: the request bodies of the device routes.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-003
@subtask  ST-API10-003-BE-06
@contract C-API10-03
@owasp   A03
"""
from apps.admin_api.schemas.devices.device_schema import (
    DeviceLimitSchema,
    DevicePairSchema,
    DeviceRegisterSchema,
    DeviceRenameSchema,
)

__all__ = ["DeviceLimitSchema", "DevicePairSchema", "DeviceRegisterSchema", "DeviceRenameSchema"]
