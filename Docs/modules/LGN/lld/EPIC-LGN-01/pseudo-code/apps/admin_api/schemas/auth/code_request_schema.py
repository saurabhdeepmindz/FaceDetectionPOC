"""
@file     apps/admin_api/schemas/auth/code_request_schema.py
@module   Access control
@description
  Administrator's six-digit code is checked and the session is issued (step 2).
  In plain words: Administrator's six-digit code is checked and the session is issued (step 2). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/code_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-02
@contract C-LGN01-02
"""

class CodeRequestSchema:
    """
    @class CodeRequestSchema
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-02
    @contract C-LGN01-02
    @owasp A03 AC-SEC-LGN-01-13
    In plain words: Administrator's six-digit code is checked and the session is issued (step 2).
    @dependencies none
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-02 | C-LGN01-02 | A03 AC-SEC-LGN-01-13
    """

    def validate_code(self):
        """
        @method CodeRequestSchema.validate_code
        @story US-LGN01-002
        """
        # TODO: The code is exactly six digits and the return page has a sane type and length
        raise NotImplementedError

    def validate_return_to(self):
        """
        @method CodeRequestSchema.validate_return_to
        @story US-LGN01-002
        """
        # TODO: The code is exactly six digits and the return page has a sane type and length
        raise NotImplementedError

