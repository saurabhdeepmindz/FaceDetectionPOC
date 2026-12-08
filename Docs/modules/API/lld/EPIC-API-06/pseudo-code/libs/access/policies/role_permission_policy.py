"""
@file     libs/access/policies/role_permission_policy.py
@module   Configuration and delivery
@description
  Request a report.
  In plain words: Request a report. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/access/policies/role_permission_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-006
@subtask  ST-API06-006-BE-11
@contract C-API06-06
"""

class RolePermissionPolicy:
    """
    @class RolePermissionPolicy
    @story US-API06-006
    @subtask ST-API06-006-BE-11
    @contract C-API06-06
    @owasp A01 AC-SEC-API-06-08
    @owasp A01 AC-SEC-API-06-09
    In plain words: Request a report.
    @dependencies none
    Class RTM: US-API06-006 | ST-API06-006-BE-11 | C-API06-06 | A01 AC-SEC-API-06-08; A01 AC-SEC-API-06-09
    """

    def allows(self):
        """
        @method RolePermissionPolicy.allows
        @story US-API06-006
        """
        # TODO: A device-scope key, a Platform user or any caller that is not a Tenant Admin gets 403 on a report route
        raise NotImplementedError

