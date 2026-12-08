"""
@file     apps/admin_api/dependencies/policy_dependency.py
@module   Access control
@description
  Read the tenant's policy values and allowed ranges (server).
  In plain words: Read the tenant's policy values and allowed ranges (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@lld-file docs/modules/TEN/lld/EPIC-TEN-06/LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-06/pseudo-code/apps/admin_api/dependencies/policy_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN06-001
@subtask  ST-TEN06-001-BE-09
@contract C-TEN06-01, C-TEN06-02
"""

class PolicyAccessDependency:
    """
    @class PolicyAccessDependency
    @story US-TEN06-001
    @subtask ST-TEN06-001-BE-09
    @contract C-TEN06-01, C-TEN06-02
    @owasp A01 AC-SEC-TEN-13-02
    In plain words: Read the tenant's policy values and allowed ranges (server).
    @dependencies AuditService.record, RolePermissionPolicy, SessionAuthenticationService, TenantScopeService, read
    Class RTM: US-TEN06-001 | ST-TEN06-001-BE-09 | C-TEN06-01, C-TEN06-02 | A01 AC-SEC-TEN-13-02
    """

    def read(self):
        """
        @method PolicyAccessDependency.read
        @story US-TEN06-001
        """
        # TODO: step 1: 1 `SessionAuthenticationService` checks the cookie and the 15-minute idle limit (refuse, 401). 2 `TenantScopeService` returns the tenant id. 3 `RolePermissionPolicy` allows `policy:read` to 20001 and, suggested, 20002; platform roles 10001 and 10002 get 403 and a refusal record (AC-SEC-TEN-13-03). 4 Return the verified caller (tenant id, role, user id). (uses `SessionAuthenticationService`, `TenantScopeService`, `RolePermissionPolicy`, `AuditService.record`)
        raise NotImplementedError

    def write(self):
        """
        @method PolicyAccessDependency.write
        @story US-TEN06-001
        """
        # TODO: step 1: 1 As `read` steps 1 and 2. 2 `RolePermissionPolicy` allows `policy:write` to 20001 only; otherwise 403, write a refusal record, store nothing (AC-SEC-TEN-13-02, 03). (uses as `read`)
        raise NotImplementedError

