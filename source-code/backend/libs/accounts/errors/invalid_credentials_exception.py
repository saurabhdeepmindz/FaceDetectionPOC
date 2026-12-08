"""
@file     libs/accounts/errors/invalid_credentials_exception.py
@module   Access control
@description
  InvalidCredentialsException: 401 INVALID_CREDENTIALS.
  In plain words: one reply for a wrong username, a wrong password, a wrong code or a locked account; it names no reason.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/errors/invalid_credentials_exception.py
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-06
@contract C-LGN01-01
"""
from libs.common import BaseApiException


class InvalidCredentialsException(BaseApiException):
    """
    @class InvalidCredentialsException
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-06
    @contract C-LGN01-01
    @owasp A07 AC-SEC-LGN-01-02
    In plain words: 401 INVALID_CREDENTIALS with one fixed message; `reason` is for the security log only and never reaches the body.
    @dependencies BaseApiException
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-06 | C-LGN01-01 | A07 AC-SEC-LGN-01-02
    """

    code = "INVALID_CREDENTIALS"
    http_status = 401
    message = "The username or password is not correct."

    def __init__(self, reason: str | None = None, attempts_left: int | None = None) -> None:
        super().__init__()
        self.reason = reason
        self.attempts_left = attempts_left  # shown to the caller; the same kind of figure for every cause
