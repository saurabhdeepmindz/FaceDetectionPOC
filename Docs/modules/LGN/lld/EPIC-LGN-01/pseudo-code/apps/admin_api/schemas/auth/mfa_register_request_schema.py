"""
@file     apps/admin_api/schemas/auth/mfa_register_request_schema.py
@module   Audit and logging
@description
  Person registers the authenticator app and the first code signs them in.
  In plain words: Person registers the authenticator app and the first code signs them in. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/mfa_register_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-009
@subtask  ST-LGN01-009-BE-02
@contract C-LGN01-09
"""

class MfaRegisterRequestSchema:
    """
    @class MfaRegisterRequestSchema
    @story US-LGN01-009
    @subtask ST-LGN01-009-BE-02
    @contract C-LGN01-09
    In plain words: Person registers the authenticator app and the first code signs them in.
    @dependencies none
    Class RTM: US-LGN01-009 | ST-LGN01-009-BE-02 | C-LGN01-09
    """

    def validate_code(self):
        """
        @method MfaRegisterRequestSchema.validate_code
        @story US-LGN01-009
        """
        # TODO: steps of MfaRegisterRequestSchema.validate_code as the LLD slice describes them
        raise NotImplementedError

