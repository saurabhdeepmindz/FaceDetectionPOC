"""
@file     libs/tenants/errors/allowance_exceeded_exception.py
@module   Tenant limits
@description
  AllowanceExceededException.
  In plain words: reason code ALLOWANCE_EXCEEDED, HTTP 429; the text holds no figures of any tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-006
@subtask  ST-PLT02-006-BE-01
"""
from libs.common import BaseApiException


class AllowanceExceededException(BaseApiException):
    """
    @class AllowanceExceededException
    @story US-PLT02-006
    @subtask ST-PLT02-006-BE-01
    In plain words: the check is refused because the tenant has used its whole monthly allowance (only when the setting that enforces it is on).
    @dependencies BaseApiException
    Class RTM: US-PLT02-006 | ST-PLT02-006-BE-01 | no contract
    """

    code = "ALLOWANCE_EXCEEDED"
    http_status = 429
    message = "The monthly allowance of this company is used up."
