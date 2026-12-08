"""
@file     libs/accounts/errors/invalid_code_exception.py
@module   Access control
@description
  InvalidCodeException: 401 INVALID_CODE.
  In plain words: one reply for a wrong, expired or already used six-digit code; it names no reason.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/errors/invalid_code_exception.py
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-08
@contract C-LGN01-02, C-LGN01-09
"""
from libs.common import BaseApiException


class InvalidCodeException(BaseApiException):
    """
    @class InvalidCodeException
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-08
    @contract C-LGN01-02, C-LGN01-09
    @owasp A07 AC-SEC-LGN-01-05
    In plain words: 401 INVALID_CODE with one fixed message; `reason` is for the security log only.
    @dependencies BaseApiException
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-08 | C-LGN01-02, C-LGN01-09 | A07 AC-SEC-LGN-01-05
    """

    code = "INVALID_CODE"
    http_status = 401
    message = "The code is not correct."

    def __init__(self, reason: str | None = None, attempts_left: int | None = None) -> None:
        super().__init__()
        self.reason = reason
        self.attempts_left = attempts_left  # shown to the caller; the same kind of figure for every cause
