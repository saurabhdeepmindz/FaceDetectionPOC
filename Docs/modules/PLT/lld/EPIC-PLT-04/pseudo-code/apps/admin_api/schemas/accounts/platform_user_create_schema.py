"""
@file     apps/admin_api/schemas/accounts/platform_user_create_schema.py
@module   Input handling
@description
  Super Administrator: add a platform administrator and send the invitation.
  In plain words: Super Administrator: add a platform administrator and send the invitation. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@lld-file docs/modules/PLT/lld/EPIC-PLT-04/LLD-EPIC-PLT-04-platform-administrators-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-04/pseudo-code/apps/admin_api/schemas/accounts/platform_user_create_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT04-002
@subtask  ST-PLT04-002-BE-05
@contract C-PLT04-02
"""

class PlatformUserCreateSchema:
    """
    @class PlatformUserCreateSchema
    @story US-PLT04-002
    @subtask ST-PLT04-002-BE-05
    @contract C-PLT04-02
    @owasp A03 AC-SEC-PLT-08-05
    In plain words: Super Administrator: add a platform administrator and send the invitation.
    @dependencies none
    Class RTM: US-PLT04-002 | ST-PLT04-002-BE-05 | C-PLT04-02 | A03 AC-SEC-PLT-08-05
    """

    def validate_fields(self):
        """
        @method PlatformUserCreateSchema.validate_fields
        @story US-PLT04-002
        """
        # TODO: Name, e-mail and role checked by type, length, format; used e-mail refused; plain text everywhere
        raise NotImplementedError

