"""
@file     libs/access/policies/role_permission_policy.py
@module   Access control
@description
  Access control: hidden buttons are refused on direct calls.
  In plain words: Access control: hidden buttons are refused on direct calls. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/policies/role_permission_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-003, US-SEC01-004
@subtask  ST-SEC01-003-BE-02
"""

class RolePermissionPolicy:
    """
    @class RolePermissionPolicy
    @story US-SEC01-003, US-SEC01-004
    @subtask ST-SEC01-003-BE-02
    @owasp A01 AC-SEC-PLT-03
    In plain words: Access control: hidden buttons are refused on direct calls.
    @dependencies ForbiddenException, PermissionCode, RoleCode
    Class RTM: US-SEC01-003, US-SEC01-004 | ST-SEC01-003-BE-02 | no contract | A01 AC-SEC-PLT-03
    """

    def allows(self, role, permission):
        """
        @method RolePermissionPolicy.allows
        @story US-SEC01-003, US-SEC01-004
        """
        # TODO: Role check on the route itself, so a hidden button is not the only protection
        raise NotImplementedError

    def require(self, role, permission):
        """
        @method RolePermissionPolicy.require
        @story US-SEC01-003, US-SEC01-004
        """
        # TODO: step 1: Look up the role in the matrix (uses `RoleCode`, `PermissionCode`)
        # TODO: step 2: Unknown role, unknown permission or a missing entry means refuse (no allow by default) (uses `ForbiddenException`)
        # TODO: step 3: Platform Support (10002) and Viewer (20002) hold read permissions only (uses matrix)
        raise NotImplementedError

    def permissions_for(self, role):
        """
        @method RolePermissionPolicy.permissions_for
        @story US-SEC01-003, US-SEC01-004
        """
        # TODO: Role check on the route itself, so a hidden button is not the only protection
        raise NotImplementedError

