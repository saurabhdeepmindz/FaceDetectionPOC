"""
@file     libs/policy/errors/group_limits_not_found_exception.py
@module   Match policy
@description
  A group has no limits of its own.
  In plain words: 404 GROUP_LIMITS_NOT_FOUND.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R122)
@lld-synced v0.1
@status   built
@story    US-API04-003, US-API04-004
@subtask  ST-API04-003-BE-10
@contract C-API04-03, C-API04-04
@owasp    A01 A03 A04 A09
"""
from libs.common import BaseApiException


class GroupLimitsNotFoundException(BaseApiException):
    """
    @class GroupLimitsNotFoundException
    @story US-API04-003
    @subtask ST-API04-003-BE-10
    In plain words: 404 GROUP_LIMITS_NOT_FOUND.
    @dependencies BaseApiException
    Class RTM: US-API04-003 | ST-API04-003-BE-10 | C-API04-03
    """

    code = "GROUP_LIMITS_NOT_FOUND"
    http_status = 404
    message = "That group has no limits of its own."
