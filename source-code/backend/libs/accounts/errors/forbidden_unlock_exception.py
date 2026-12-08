"""
@file     libs/accounts/errors/forbidden_unlock_exception.py
@module   Access control
@description
  ForbiddenUnlockException: 403, a person who may not unlock tried to.
  In plain words: one fixed reply; the refusal is audited by the caller.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/errors/forbidden_unlock_exception.py
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-08
@contract C-LGN01-03
"""
from libs.common import BaseApiException


class ForbiddenUnlockException(BaseApiException):
    """
    @class ForbiddenUnlockException
    @story US-LGN01-003
    @subtask ST-LGN01-003-BE-08
    @contract C-LGN01-03
    @owasp A01 AC-SEC-LGN-01-03
    In plain words: 403 FORBIDDEN_UNLOCK with one fixed message; only the named approver may unlock.
    @dependencies BaseApiException
    Class RTM: US-LGN01-003 | ST-LGN01-003-BE-08 | C-LGN01-03 | A01 AC-SEC-LGN-01-03
    """

    code = "FORBIDDEN_UNLOCK"
    http_status = 403
    message = "You are not allowed to unlock this account."
