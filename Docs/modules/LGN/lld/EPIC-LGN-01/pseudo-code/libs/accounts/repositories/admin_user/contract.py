"""
@file     libs/accounts/repositories/admin_user/contract.py
@module   Access control
@description
  Administrator's username and password are checked (step 1).
  In plain words: Administrator's username and password are checked (step 1). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/repositories/admin_user/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-08
@contract C-LGN01-01
"""

class AdminUserRepository:
    """
    @class AdminUserRepository
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-08
    @contract C-LGN01-01
    In plain words: Administrator's username and password are checked (step 1).
    @dependencies none
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-08 | C-LGN01-01
    """

    def get_by_username(self):
        """
        @method AdminUserRepository.get_by_username
        @story US-LGN01-001
        """
        # TODO: steps of AdminUserRepository.get_by_username as the LLD slice describes them
        raise NotImplementedError

    def get_by_id(self):
        """
        @method AdminUserRepository.get_by_id
        @story US-LGN01-001
        """
        # TODO: steps of AdminUserRepository.get_by_id as the LLD slice describes them
        raise NotImplementedError

    def bump_failed_attempts(self):
        """
        @method AdminUserRepository.bump_failed_attempts
        @story US-LGN01-001
        """
        # TODO: steps of AdminUserRepository.bump_failed_attempts as the LLD slice describes them
        raise NotImplementedError

    def set_locked(self):
        """
        @method AdminUserRepository.set_locked
        @story US-LGN01-001
        """
        # TODO: steps of AdminUserRepository.set_locked as the LLD slice describes them
        raise NotImplementedError

    def clear_attempts(self):
        """
        @method AdminUserRepository.clear_attempts
        @story US-LGN01-001
        """
        # TODO: steps of AdminUserRepository.clear_attempts as the LLD slice describes them
        raise NotImplementedError

