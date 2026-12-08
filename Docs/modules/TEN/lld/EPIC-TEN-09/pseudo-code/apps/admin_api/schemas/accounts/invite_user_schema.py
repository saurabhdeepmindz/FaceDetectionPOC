"""
@file     apps/admin_api/schemas/accounts/invite_user_schema.py
@module   Input handling
@description
  check_role [security].
  In plain words: check_role [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/apps/admin_api/schemas/accounts/invite_user_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-002
@subtask  ST-TEN09-002-BE-03
@contract C-TEN09-02
"""

class InviteUserSchema:
    """
    @class InviteUserSchema
    @story US-TEN09-002
    @subtask ST-TEN09-002-BE-03
    @contract C-TEN09-02
    @owasp A01 AC-SEC-TEN-16-04
    @owasp A03 AC-SEC-TEN-16-12
    In plain words: check_role [security].
    @dependencies none
    Class RTM: US-TEN09-002 | ST-TEN09-002-BE-03 | C-TEN09-02 | A01 AC-SEC-TEN-16-04; A03 AC-SEC-TEN-16-12
    """

    def check_email(self):
        """
        @method InviteUserSchema.check_email
        @story US-TEN09-002
        """
        # TODO: Only Administrator or Viewer of the inviter's own tenant can be set as role; a platform role or other value is refused
        raise NotImplementedError

