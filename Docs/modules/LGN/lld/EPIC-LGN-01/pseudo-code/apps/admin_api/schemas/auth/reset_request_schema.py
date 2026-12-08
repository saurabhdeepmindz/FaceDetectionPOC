"""
@file     apps/admin_api/schemas/auth/reset_request_schema.py
@module   Configuration and delivery
@description
  Person asks for an administrator-approved reset of the password or the app.
  In plain words: Person asks for an administrator-approved reset of the password or the app. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/reset_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-02
@contract C-LGN01-10
"""

class ResetRequestSchema:
    """
    @class ResetRequestSchema
    @story US-LGN01-010
    @subtask ST-LGN01-010-BE-02
    @contract C-LGN01-10
    @owasp A03 AC-SEC-LGN-01-13
    In plain words: Person asks for an administrator-approved reset of the password or the app.
    @dependencies none
    Class RTM: US-LGN01-010 | ST-LGN01-010-BE-02 | C-LGN01-10 | A03 AC-SEC-LGN-01-13
    """

    def validate_username(self):
        """
        @method ResetRequestSchema.validate_username
        @story US-LGN01-010
        """
        # TODO: The reset username and kind are checked; a wrong type, length or format names the field
        raise NotImplementedError

    def validate_kind(self):
        """
        @method ResetRequestSchema.validate_kind
        @story US-LGN01-010
        """
        # TODO: The reset username and kind are checked; a wrong type, length or format names the field
        raise NotImplementedError

