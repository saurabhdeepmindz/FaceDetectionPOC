"""
@file     apps/admin_api/dependencies/role_dependency.py
@module   Access control
@description
  returns the route guard; the permission is named on the route itself.
  In plain words: returns the route guard; the permission is named on the route itself. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/dependencies/role_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-003
@subtask  ST-SEC01-003-BE-03
"""

class RoleDependency:
    """
    @class RoleDependency
    @story US-SEC01-003
    @subtask ST-SEC01-003-BE-03
    In plain words: returns the route guard; the permission is named on the route itself.
    @dependencies none
    Class RTM: US-SEC01-003 | ST-SEC01-003-BE-03 | no contract
    """

    def require(self, permission):
        """
        @method RoleDependency.require
        @story US-SEC01-003
        """
        # TODO: steps of RoleDependency.require as the LLD slice describes them
        raise NotImplementedError

