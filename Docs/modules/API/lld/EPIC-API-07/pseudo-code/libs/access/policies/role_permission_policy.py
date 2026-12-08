"""
@file     libs/access/policies/role_permission_policy.py
@module   Input handling
@description
  is_allowed. Allowed: 20001 Tenant Admin and an administrator-scope key. Refused: 20002 Viewer and; 10001 and 10002 (B-05, section 11).
  In plain words: is_allowed. Allowed: 20001 Tenant Admin and an administrator-scope key. Refused: 20002 Viewer and; 10001 and 10002 (B-05, section 11). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/libs/access/policies/role_permission_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-002
@subtask  ST-API07-002-BE-04
@contract C-API07-02
"""

class RolePermissionPolicy:
    """
    @class RolePermissionPolicy
    @story US-API07-002
    @subtask ST-API07-002-BE-04
    @contract C-API07-02
    @owasp A01 AC-SEC-API-07-03
    @owasp A01 AC-SEC-API-07-04
    @owasp A01 AC-SEC-API-07-15
    In plain words: is_allowed. Allowed: 20001 Tenant Admin and an administrator-scope key. Refused: 20002 Viewer and; 10001 and 10002 (B-05, section 11).
    @dependencies none
    Class RTM: US-API07-002 | ST-API07-002-BE-04 | C-API07-02 | A01 AC-SEC-API-07-03; A01 AC-SEC-API-07-04; A01 AC-SEC-API-07-15
    """

    def suggested(self):
        """
        @method RolePermissionPolicy.suggested
        @story US-API07-002
        """
        # TODO: Role check on the route itself: a Viewer is refused on a direct call
        raise NotImplementedError

