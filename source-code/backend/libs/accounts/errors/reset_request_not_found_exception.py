"""
@file     libs/accounts/errors/reset_request_not_found_exception.py
@module   Accounts
@description
  Refusal for a reset request that does not exist.
  In plain words: 404 RESET_REQUEST_NOT_FOUND with one fixed message.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-011
@subtask  ST-LGN01-011-BE-04
@contract C-LGN01-11
"""
from libs.common import BaseApiException


class ResetRequestNotFoundException(BaseApiException):
    """
    @class ResetRequestNotFoundException
    @story US-LGN01-011
    @subtask ST-LGN01-011-BE-04
    @contract C-LGN01-11
    In plain words: 404 RESET_REQUEST_NOT_FOUND.
    @dependencies BaseApiException
    Class RTM: US-LGN01-011 | ST-LGN01-011-BE-04 | C-LGN01-11
    """

    code = "RESET_REQUEST_NOT_FOUND"
    http_status = 404
    message = "That reset request was not found."
