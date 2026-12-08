"""
@file     libs/accounts/repositories/auth_link/contract.py
@module   Audit and logging
@description
  Invitation and reset links are created, checked and used once.
  In plain words: Invitation and reset links are created, checked and used once. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/repositories/auth_link/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-07
@contract C-LGN01-06
"""

class AuthLinkRepository:
    """
    @class AuthLinkRepository
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-07
    @contract C-LGN01-06
    In plain words: Invitation and reset links are created, checked and used once.
    @dependencies none
    Class RTM: US-LGN01-007 | ST-LGN01-007-BE-07 | C-LGN01-06
    """

    def insert(self):
        """
        @method AuthLinkRepository.insert
        @story US-LGN01-007
        """
        # TODO: steps of AuthLinkRepository.insert as the LLD slice describes them
        raise NotImplementedError

    def find_by_hash(self):
        """
        @method AuthLinkRepository.find_by_hash
        @story US-LGN01-007
        """
        # TODO: steps of AuthLinkRepository.find_by_hash as the LLD slice describes them
        raise NotImplementedError

    def cancel_open_for_user(self):
        """
        @method AuthLinkRepository.cancel_open_for_user
        @story US-LGN01-007
        """
        # TODO: steps of AuthLinkRepository.cancel_open_for_user as the LLD slice describes them
        raise NotImplementedError

    def mark_used(self):
        """
        @method AuthLinkRepository.mark_used
        @story US-LGN01-007
        """
        # TODO: steps of AuthLinkRepository.mark_used as the LLD slice describes them
        raise NotImplementedError

