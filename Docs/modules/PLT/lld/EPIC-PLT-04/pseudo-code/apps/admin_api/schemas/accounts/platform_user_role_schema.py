"""
@file     apps/admin_api/schemas/accounts/platform_user_role_schema.py
@module   Configuration and delivery
@description
  Super Administrator: change the role of another platform administrator.
  In plain words: Super Administrator: change the role of another platform administrator. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/apps/admin_api/schemas/accounts/platform_user_role_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-005
@subtask  ST-PLT04-005-BE-03
@contract C-PLT04-05
"""

class PlatformUserRoleSchema:
    """
    @class PlatformUserRoleSchema
    @story US-PLT04-005
    @subtask ST-PLT04-005-BE-03
    @contract C-PLT04-05
    @owasp A01 AC-SEC-PLT-08-04
    In plain words: Super Administrator: change the role of another platform administrator.
    @dependencies none
    Class RTM: US-PLT04-005 | ST-PLT04-005-BE-03 | C-PLT04-05 | A01 AC-SEC-PLT-08-04
    """

    def validate_role(self):
        """
        @method PlatformUserRoleSchema.validate_role
        @story US-PLT04-005
        """
        # TODO: Role limited to the two values; the role body is for the user named in the path; nobody raises their own role
        raise NotImplementedError

