"""
@file     libs/access/policies/role_permission_policy.py
@module   Audit and logging
@description
  Protect gate-limit changes: platform range, roles and audit.
  In plain words: Protect gate-limit changes: platform range, roles and audit. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/access/policies/role_permission_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API04-004
@subtask  ST-API04-004-BE-03
@contract C-API04-04
"""

class RolePermissionPolicy:
    """
    @class RolePermissionPolicy
    @story US-API04-004
    @subtask ST-API04-004-BE-03
    @contract C-API04-04
    @owasp A01 AC-SEC-API-04-03
    @owasp A01 AC-SEC-API-04-04
    In plain words: Protect gate-limit changes: platform range, roles and audit.
    @dependencies AuditService.record
    Class RTM: US-API04-004 | ST-API04-004-BE-03 | C-API04-04 | A01 AC-SEC-API-04-03; A01 AC-SEC-API-04-04
    """

    def allows(self):
        """
        @method RolePermissionPolicy.allows
        @story US-API04-004
        """
        # TODO: step 1: Control (A01, AC-SEC-API-04-03 and -04): the permission `gate_limits.write` is granted to Tenant Admin (20001) only; a device-scope key, Viewer (20002) and Platform Support (10002) are refused with 403 `FORBIDDEN` and a security-log entry. Platform Super Admin (10001) only where EPIC-TEN-06 allows it. (uses `AuditService.record`)
        raise NotImplementedError

