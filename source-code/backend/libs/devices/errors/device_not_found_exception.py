"""
@file     libs/devices/errors/device_not_found_exception.py
@module   Device registry
@description
  404 for a device.
  In plain words: DEVICE_NOT_FOUND; a device of another tenant gets the same 404 as one that does not exist.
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


class DeviceNotFoundException(BaseApiException):
    """
    @class DeviceNotFoundException
    @story US-API10-003
    @subtask ST-API10-003-BE-01
    @contract C-API10-03
    In plain words: 404 DEVICE_NOT_FOUND.
    @dependencies BaseApiException
    Class RTM: US-API10-003 | ST-API10-003-BE-01 | C-API10-03 | A01
    """

    code = "DEVICE_NOT_FOUND"
    http_status = 404
    message = "That device was not found."
