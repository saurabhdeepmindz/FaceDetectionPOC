"""
@file     apps/admin_api/schemas/auth/login_request_schema.py
@module   Access control
@description
  Administrator's username and password are checked (step 1).
  In plain words: Administrator's username and password are checked (step 1). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/login_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-02
@contract C-LGN01-01
"""

class LoginRequestSchema:
    """
    @class LoginRequestSchema
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-02
    @contract C-LGN01-01
    @owasp A03 AC-SEC-LGN-01-13
    In plain words: Administrator's username and password are checked (step 1).
    @dependencies none
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-02 | C-LGN01-01 | A03 AC-SEC-LGN-01-13
    """

    def validate_username(self):
        """
        @method LoginRequestSchema.validate_username
        @story US-LGN01-001
        """
        # TODO: Username and password are checked for type and length; markup and quotes stay plain text; the field is named in the refusal
        raise NotImplementedError

    def validate_password(self):
        """
        @method LoginRequestSchema.validate_password
        @story US-LGN01-001
        """
        # TODO: Username and password are checked for type and length; markup and quotes stay plain text; the field is named in the refusal
        raise NotImplementedError

