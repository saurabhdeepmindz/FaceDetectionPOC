"""
@file     libs/accounts/policies/role_ceiling_policy.py
@module   Input handling
@description
  RoleCeilingPolicy allows_grant(inviter_role, target_role) [security].
  In plain words: RoleCeilingPolicy allows_grant(inviter_role, target_role) [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-09
@lld-file docs/modules/TEN/lld/EPIC-TEN-09/LLD-EPIC-TEN-09-tenant-users-and-roles-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-09/pseudo-code/libs/accounts/policies/role_ceiling_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN09-002
@subtask  ST-TEN09-002-BE-06
@contract C-TEN09-02
"""

class RoleCeilingPolicy:
    """
    @class RoleCeilingPolicy
    @story US-TEN09-002
    @subtask ST-TEN09-002-BE-06
    @contract C-TEN09-02
    @owasp A01 AC-SEC-TEN-16-05
    In plain words: RoleCeilingPolicy allows_grant(inviter_role, target_role) [security].
    @dependencies none
    Class RTM: US-TEN09-002 | ST-TEN09-002-BE-06 | C-TEN09-02 | A01 AC-SEC-TEN-16-05
    """

    def run(self):
        """
        @method RoleCeilingPolicy.run
        @story US-TEN09-002
        """
        # TODO: No one raises their own role or invites a role above their own
        raise NotImplementedError

