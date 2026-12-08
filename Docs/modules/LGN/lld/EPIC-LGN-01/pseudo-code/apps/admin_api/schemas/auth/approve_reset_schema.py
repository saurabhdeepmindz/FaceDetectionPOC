"""
@file     apps/admin_api/schemas/auth/approve_reset_schema.py
@module   Configuration and delivery
@description
  Named approver approves a reset and the one-time link is sent.
  In plain words: Named approver approves a reset and the one-time link is sent. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/approve_reset_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-011
@subtask  ST-LGN01-011-BE-02
@contract C-LGN01-11
"""

class ApproveResetSchema:
    """
    @class ApproveResetSchema
    @story US-LGN01-011
    @subtask ST-LGN01-011-BE-02
    @contract C-LGN01-11
    In plain words: Named approver approves a reset and the one-time link is sent.
    @dependencies none
    Class RTM: US-LGN01-011 | ST-LGN01-011-BE-02 | C-LGN01-11
    """

    def validate_request_id(self):
        """
        @method ApproveResetSchema.validate_request_id
        @story US-LGN01-011
        """
        # TODO: steps of ApproveResetSchema.validate_request_id as the LLD slice describes them
        raise NotImplementedError

    def validate_idempotency_key(self):
        """
        @method ApproveResetSchema.validate_idempotency_key
        @story US-LGN01-011
        """
        # TODO: steps of ApproveResetSchema.validate_idempotency_key as the LLD slice describes them
        raise NotImplementedError

