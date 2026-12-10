"""
@file     libs/accounts/errors/last_super_admin_exception.py
@module   Accounts
@description
  Refusal for the removal of the last active Super Administrator.
  In plain words: 409 LAST_SUPER_ADMIN with one fixed message that tells what to do first.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT04-006, US-PLT04-013
@subtask  ST-PLT04-006-BE-03
@contract C-PLT04-06
"""
from libs.common import BaseApiException


class LastSuperAdminException(BaseApiException):
    """
    @class LastSuperAdminException
    @story US-PLT04-006, US-PLT04-013
    @subtask ST-PLT04-006-BE-03
    @contract C-PLT04-06
    In plain words: 409 LAST_SUPER_ADMIN; at least one active Super Administrator must remain.
    @dependencies BaseApiException
    Class RTM: US-PLT04-006 | ST-PLT04-006-BE-03 | C-PLT04-06
    """

    code = "LAST_SUPER_ADMIN"
    http_status = 409
    message = "This change is not allowed. Make another administrator a Super Administrator first."
