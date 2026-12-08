"""
@file     libs/accounts/errors/account_locked_exception.py
@module   Access control
@description
  AccountLockedException: an internal signal only.
  In plain words: the sign-in service raises it when the account is locked and turns it into the generic invalid-credentials reply; no 423 and no ACCOUNT_LOCKED answer exists (DR-15).
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/errors/account_locked_exception.py
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-07
@contract C-LGN01-01
"""


class AccountLockedException(Exception):
    """
    @class AccountLockedException
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-07
    @contract C-LGN01-01
    @owasp A07 AC-SEC-LGN-01-04
    In plain words: not an API error (no code, no status), so it can never be shown to the caller by accident.
    @dependencies none
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-07 | C-LGN01-01 | A07 AC-SEC-LGN-01-04
    """

    def __init__(self, user_id: str) -> None:
        super().__init__("account locked")
        self.user_id = user_id
