"""
@file     libs/parameters/errors/parameter_conflict_exception.py
@module   Tenant parameters
@description
  409 for a request that cannot be made or decided now.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-002, US-PLT05-005
@subtask  ST-PLT05-002-BE-01
@contract C-PLT05-02, C-PLT05-05
@owasp   A01 A04
"""
from libs.common import BaseApiException


class ParameterConflictException(BaseApiException):
    """
    @class ParameterConflictException
    @story US-PLT05-002, US-PLT05-005
    @subtask ST-PLT05-002-BE-01
    @contract C-PLT05-02, C-PLT05-05
    In plain words: 409 PARAMETER_CONFLICT with a hint: a request is already waiting, the request was already decided, or the value is outside the range now.
    @dependencies BaseApiException
    Class RTM: US-PLT05-002 | ST-PLT05-002-BE-01 | C-PLT05-02 | A04
    """

    code = "PARAMETER_CONFLICT"
    http_status = 409
    message = "That parameter change cannot be made now."
