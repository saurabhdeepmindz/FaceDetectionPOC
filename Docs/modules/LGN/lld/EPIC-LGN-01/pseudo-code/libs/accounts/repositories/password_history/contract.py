"""
@file     libs/accounts/repositories/password_history/contract.py
@module   Audit and logging
@description
  Person sets a new password from an invitation or an approved reset.
  In plain words: Person sets a new password from an invitation or an approved reset. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/repositories/password_history/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-06
@contract C-LGN01-07
"""

class PasswordHistoryRepository:
    """
    @class PasswordHistoryRepository
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-06
    @contract C-LGN01-07
    In plain words: Person sets a new password from an invitation or an approved reset.
    @dependencies none
    Class RTM: US-LGN01-008 | ST-LGN01-008-BE-06 | C-LGN01-07
    """

    def last_five(self):
        """
        @method PasswordHistoryRepository.last_five
        @story US-LGN01-008
        """
        # TODO: steps of PasswordHistoryRepository.last_five as the LLD slice describes them
        raise NotImplementedError

    def add(self):
        """
        @method PasswordHistoryRepository.add
        @story US-LGN01-008
        """
        # TODO: steps of PasswordHistoryRepository.add as the LLD slice describes them
        raise NotImplementedError

