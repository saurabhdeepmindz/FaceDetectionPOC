"""
@file     apps/admin_api/schemas/auth/set_password_request_schema.py
@module   Audit and logging
@description
  Person sets a new password from an invitation or an approved reset.
  In plain words: Person sets a new password from an invitation or an approved reset. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/set_password_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-02
@contract C-LGN01-07
"""

class SetPasswordRequestSchema:
    """
    @class SetPasswordRequestSchema
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-02
    @contract C-LGN01-07
    @owasp A03 AC-SEC-LGN-01-13
    In plain words: Person sets a new password from an invitation or an approved reset.
    @dependencies none
    Class RTM: US-LGN01-008 | ST-LGN01-008-BE-02 | C-LGN01-07 | A03 AC-SEC-LGN-01-13
    """

    def validate_lengths(self):
        """
        @method SetPasswordRequestSchema.validate_lengths
        @story US-LGN01-008
        """
        # TODO: New and repeat password are checked for type and length; a very long text is refused and nothing is saved
        raise NotImplementedError

    def validate_match(self):
        """
        @method SetPasswordRequestSchema.validate_match
        @story US-LGN01-008
        """
        # TODO: New and repeat password are checked for type and length; a very long text is refused and nothing is saved
        raise NotImplementedError

