"""
@file     libs/parameters/errors/parameter_request_not_found_exception.py
@module   Tenant parameters
@description
  404 for a request that is not there or not the person's own.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-003
@subtask  ST-PLT05-003-BE-01
@contract C-PLT05-03
@owasp   A01
"""
from libs.common import BaseApiException


class ParameterRequestNotFoundException(BaseApiException):
    """
    @class ParameterRequestNotFoundException
    @story US-PLT05-003
    @subtask ST-PLT05-003-BE-01
    @contract C-PLT05-03
    In plain words: 404 PARAMETER_REQUEST_NOT_FOUND; the same answer for a request of another tenant.
    @dependencies BaseApiException
    Class RTM: US-PLT05-003 | ST-PLT05-003-BE-01 | C-PLT05-03
    """

    code = "PARAMETER_REQUEST_NOT_FOUND"
    http_status = 404
    message = "That parameter request was not found."
