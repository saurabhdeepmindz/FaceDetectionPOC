"""
@file     libs/accounts/errors/already_decided_exception.py
@module   Accounts
@description
  Refusal for a reset request that was already decided.
  In plain words: 409 ALREADY_DECIDED with one fixed message.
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


class AlreadyDecidedException(BaseApiException):
    """
    @class AlreadyDecidedException
    @story US-LGN01-011
    @subtask ST-LGN01-011-BE-04
    @contract C-LGN01-11
    In plain words: 409 ALREADY_DECIDED; the request was approved, replaced or has expired.
    @dependencies BaseApiException
    Class RTM: US-LGN01-011 | ST-LGN01-011-BE-04 | C-LGN01-11
    """

    code = "ALREADY_DECIDED"
    http_status = 409
    message = "That request was already decided."
