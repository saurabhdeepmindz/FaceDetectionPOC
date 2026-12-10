"""
@file     libs/devices/errors/device_conflict_exception.py
@module   Device registry
@description
  409 for a device.
  In plain words: DEVICE_CONFLICT with a hint: the device is revoked, already revoked, already paired, or the tenant has the most devices allowed.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-003
@subtask  ST-API10-003-BE-01
@contract C-API10-03
@owasp   A01 A02 A04 A09
"""
from libs.common import BaseApiException


class DeviceConflictException(BaseApiException):
    """
    @class DeviceConflictException
    @story US-API10-003
    @subtask ST-API10-003-BE-01
    @contract C-API10-03
    In plain words: 409 DEVICE_CONFLICT.
    @dependencies BaseApiException
    Class RTM: US-API10-003 | ST-API10-003-BE-01 | C-API10-03 | A01
    """

    code = "DEVICE_CONFLICT"
    http_status = 409
    message = "That cannot be done to this device now."
