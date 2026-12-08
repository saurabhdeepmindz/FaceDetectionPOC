"""
@file     libs/accounts/errors/user_not_found_exception.py
@module   Accounts
@description
  Refusal for a reset request that does not exist.
  In plain words: 404 USER_NOT_FOUND with one fixed message.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-10
@contract C-LGN01-03
"""
from libs.common import BaseApiException


class UserNotFoundException(BaseApiException):
    """
    @class UserNotFoundException
    @story US-LGN01-003
    @subtask ST-LGN01-003-BE-10
    @contract C-LGN01-03
    In plain words: 404 USER_NOT_FOUND.
    @dependencies BaseApiException
    Class RTM: US-LGN01-003 | ST-LGN01-003-BE-10 | C-LGN01-03
    """

    code = "USER_NOT_FOUND"
    http_status = 404
    message = "That account was not found."
