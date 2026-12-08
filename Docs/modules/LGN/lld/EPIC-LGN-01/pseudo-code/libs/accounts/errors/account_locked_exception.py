"""
@file     libs/accounts/errors/account_locked_exception.py
@module   Access control
@description
  internal signal only: the service turns it into the generic 401 invalid-credentials reply; no 423 and no ACCOUNT_LOCKED answer, DR-15.
  In plain words: internal signal only: the service turns it into the generic 401 invalid-credentials reply; no 423 and no ACCOUNT_LOCKED answer, DR-15. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/errors/account_locked_exception.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-07
@contract C-LGN01-01, C-LGN01-02
"""

class AccountLockedException:
    """
    @class AccountLockedException
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-07
    @contract C-LGN01-01, C-LGN01-02
    In plain words: internal signal only: the service turns it into the generic 401 invalid-credentials reply; no 423 and no ACCOUNT_LOCKED answer, DR-15.
    @dependencies none
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-07 | C-LGN01-01, C-LGN01-02
    """

    def run(self):
        """
        @method AccountLockedException.run
        @story US-LGN01-001
        """
        # TODO: steps of AccountLockedException.run as the LLD slice describes them
        raise NotImplementedError

