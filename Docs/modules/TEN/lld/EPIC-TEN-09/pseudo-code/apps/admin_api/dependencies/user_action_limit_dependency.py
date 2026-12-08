"""
@file     apps/admin_api/dependencies/user_action_limit_dependency.py
@module   Input handling
@description
  limit_user_actions(action) for invite; reset [security].
  In plain words: limit_user_actions(action) for invite; reset [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/apps/admin_api/dependencies/user_action_limit_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-002
@subtask  ST-TEN09-002-BE-02
@contract C-TEN09-02
"""

class user_action_limit_dependency:
    """
    @class user_action_limit_dependency
    @story US-TEN09-002
    @subtask ST-TEN09-002-BE-02
    @contract C-TEN09-02
    @owasp A07 AC-SEC-TEN-16-11
    In plain words: limit_user_actions(action) for invite; reset [security].
    @dependencies none
    Class RTM: US-TEN09-002 | ST-TEN09-002-BE-02 | C-TEN09-02 | A07 AC-SEC-TEN-16-11
    """

    def resend(self):
        """
        @method user_action_limit_dependency.resend
        @story US-TEN09-002
        """
        # TODO: Repeated invitations, resends, resets and redeems are limited with the wait time
        raise NotImplementedError

