"""
@file     apps/admin_api/schemas/auth/link_check_request_schema.py
@module   Audit and logging
@description
  Invitation and reset links are created, checked and used once.
  In plain words: Invitation and reset links are created, checked and used once. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/link_check_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-02
@contract C-LGN01-06
"""

class LinkCheckRequestSchema:
    """
    @class LinkCheckRequestSchema
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-02
    @contract C-LGN01-06
    In plain words: Invitation and reset links are created, checked and used once.
    @dependencies none
    Class RTM: US-LGN01-007 | ST-LGN01-007-BE-02 | C-LGN01-06
    """

    def validate_token(self):
        """
        @method LinkCheckRequestSchema.validate_token
        @story US-LGN01-007
        """
        # TODO: steps of LinkCheckRequestSchema.validate_token as the LLD slice describes them
        raise NotImplementedError

