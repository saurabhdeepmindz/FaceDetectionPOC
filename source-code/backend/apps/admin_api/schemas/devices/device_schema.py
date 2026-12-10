"""
@file     apps/admin_api/schemas/devices/device_schema.py
@module   Device registry
@description
  The request bodies of the device routes.
  In plain words: every field is text and nothing else is accepted; the tenant is never in a body.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-003, US-API10-004
@subtask  ST-API10-003-BE-06
@contract C-API10-03, C-API10-04
@owasp   A03
"""
from pydantic import StrictInt, StrictStr

from libs.common import StrictRequestModel


class DeviceRegisterSchema(StrictRequestModel):
    """
    @class DeviceRegisterSchema
    @story US-API10-003
    @subtask ST-API10-003-BE-06
    In plain words: a `name` and a `type`.
    """

    name: StrictStr
    type: StrictStr


class DeviceRenameSchema(StrictRequestModel):
    """
    @class DeviceRenameSchema
    @story US-API10-003
    @subtask ST-API10-003-BE-06
    In plain words: a new `name`.
    """

    name: StrictStr


class DevicePairSchema(StrictRequestModel):
    """
    @class DevicePairSchema
    @story US-API10-004
    @subtask ST-API10-004-BE-02
    In plain words: the pairing `code` as typed.
    """

    code: StrictStr


class DeviceLimitSchema(StrictRequestModel):
    """
    @class DeviceLimitSchema
    @story US-API10-008
    @subtask ST-API10-008-BE-03
    In plain words: the requests a minute as a whole number, or null to use the tenant's limit.
    """

    limit: StrictInt | None
