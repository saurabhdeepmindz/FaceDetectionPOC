"""
@file     apps/admin_api/schemas/parameters/parameter_schema.py
@module   Tenant parameters
@description
  The request bodies of the parameter routes.
  In plain words: a whole number is a number (text or true/false is refused); the reason is text; nothing else is accepted.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-002, US-PLT05-005, US-PLT05-006
@subtask  ST-PLT05-002-BE-01
@contract C-PLT05-02, C-PLT05-05, C-PLT05-06
@owasp   A01 A03 A09 AC-SEC-PLT05-002
"""
from pydantic import StrictInt, StrictStr

from libs.common import StrictRequestModel


class ParameterAskSchema(StrictRequestModel):
    """
    @class ParameterAskSchema
    @story US-PLT05-002
    @subtask ST-PLT05-002-BE-01
    In plain words: `key`, a whole `value` and a `reason`.
    """

    key: StrictStr
    value: StrictInt
    reason: StrictStr


class ParameterApproveSchema(StrictRequestModel):
    """
    @class ParameterApproveSchema
    @story US-PLT05-005
    @subtask ST-PLT05-005-BE-01
    In plain words: an optional `note`.
    """

    note: StrictStr | None = None


class ParameterRejectSchema(StrictRequestModel):
    """
    @class ParameterRejectSchema
    @story US-PLT05-006
    @subtask ST-PLT05-006-BE-01
    In plain words: a `reason` (checked by the service: 3 to 300 characters).
    """

    reason: StrictStr


class ParameterSetSchema(StrictRequestModel):
    """
    @class ParameterSetSchema
    @story US-PLT05-005
    @subtask ST-PLT05-005-BE-01
    In plain words: the new whole `value` and the `reason` of a direct change by the platform.
    """

    value: StrictInt
    reason: StrictStr
