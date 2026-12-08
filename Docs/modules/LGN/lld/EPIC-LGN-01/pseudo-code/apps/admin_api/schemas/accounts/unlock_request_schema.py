"""
@file     apps/admin_api/schemas/accounts/unlock_request_schema.py
@module   Input handling
@description
  Account is locked after five wrong attempts and unlocked only by an administrator.
  In plain words: Account is locked after five wrong attempts and unlocked only by an administrator. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/accounts/unlock_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-05
@contract C-LGN01-03
"""

class UnlockRequestSchema:
    """
    @class UnlockRequestSchema
    @story US-LGN01-003
    @subtask ST-LGN01-003-BE-05
    @contract C-LGN01-03
    In plain words: Account is locked after five wrong attempts and unlocked only by an administrator.
    @dependencies none
    Class RTM: US-LGN01-003 | ST-LGN01-003-BE-05 | C-LGN01-03
    """

    def validate_user_id(self):
        """
        @method UnlockRequestSchema.validate_user_id
        @story US-LGN01-003
        """
        # TODO: steps of UnlockRequestSchema.validate_user_id as the LLD slice describes them
        raise NotImplementedError

    def validate_reason(self):
        """
        @method UnlockRequestSchema.validate_reason
        @story US-LGN01-003
        """
        # TODO: steps of UnlockRequestSchema.validate_reason as the LLD slice describes them
        raise NotImplementedError

