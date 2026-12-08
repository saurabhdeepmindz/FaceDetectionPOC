"""
@file     libs/accounts/repositories/admin_session/contract.py
@module   Access control
@description
  Administrator's six-digit code is checked and the session is issued (step 2).
  In plain words: Administrator's six-digit code is checked and the session is issued (step 2). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/repositories/admin_session/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-09
@contract C-LGN01-02, C-LGN01-04
"""

class AdminSessionRepository:
    """
    @class AdminSessionRepository
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-09
    @contract C-LGN01-02, C-LGN01-04
    In plain words: Administrator's six-digit code is checked and the session is issued (step 2).
    @dependencies none
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-09 | C-LGN01-02, C-LGN01-04
    """

    def create(self):
        """
        @method AdminSessionRepository.create
        @story US-LGN01-002
        """
        # TODO: steps of AdminSessionRepository.create as the LLD slice describes them
        raise NotImplementedError

    def end_all_for_user(self):
        """
        @method AdminSessionRepository.end_all_for_user
        @story US-LGN01-002
        """
        # TODO: steps of AdminSessionRepository.end_all_for_user as the LLD slice describes them
        raise NotImplementedError

    def find_by_refresh_hash(self):
        """
        @method AdminSessionRepository.find_by_refresh_hash
        @story US-LGN01-002
        """
        # TODO: steps of AdminSessionRepository.find_by_refresh_hash as the LLD slice describes them
        raise NotImplementedError

    def rotate_refresh(self):
        """
        @method AdminSessionRepository.rotate_refresh
        @story US-LGN01-002
        """
        # TODO: steps of AdminSessionRepository.rotate_refresh as the LLD slice describes them
        raise NotImplementedError

    def mark_ended(self):
        """
        @method AdminSessionRepository.mark_ended
        @story US-LGN01-002
        """
        # TODO: steps of AdminSessionRepository.mark_ended as the LLD slice describes them
        raise NotImplementedError

    def touch_last_action(self):
        """
        @method AdminSessionRepository.touch_last_action
        @story US-LGN01-002
        """
        # TODO: steps of AdminSessionRepository.touch_last_action as the LLD slice describes them
        raise NotImplementedError

