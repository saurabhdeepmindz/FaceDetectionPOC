"""
@file     libs/access/services/access_guard_service.py
@module   Access control
@description
  Access control: guards on every route, public list and refuse when a check fails.
  In plain words: Access control: guards on every route, public list and refuse when a check fails. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/services/access_guard_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-05
@contract C-SEC01-01
"""

class AccessGuardService:
    """
    @class AccessGuardService
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-05
    @contract C-SEC01-01
    @owasp A01 AC-SEC-PLT-01
    @owasp A04 AC-SEC-PLT-23
    In plain words: Access control: guards on every route, public list and refuse when a check fails.
    @dependencies AuditService.record, MetricsService.count_refusal, RolePermissionPolicy.require, SecurityLogService.refusal
    Class RTM: US-SEC01-001 | ST-SEC01-001-BE-05 | C-SEC01-01 | A01 AC-SEC-PLT-01; A04 AC-SEC-PLT-23
    """

    def authorize_key(self, raw_key, permission):
        """
        @method AccessGuardService.authorize_key
        @story US-SEC01-001
        """
        # TODO: step 1: Authenticate, then ask the role policy (uses the two authentication services, `RolePermissionPolicy.require`)
        # TODO: step 2: Any exception inside steps 1 to 2 is caught: call `refuse` and raise `ServiceUnavailableException`; never return a principal (uses `AccessGuardService.refuse`)
        raise NotImplementedError

    def authorize_session(self, token, permission, route_tenant_id):
        """
        @method AccessGuardService.authorize_session
        @story US-SEC01-001
        """
        # TODO: Every route has a guard or is on the five-route public list; a refusal is logged
        raise NotImplementedError

    def refuse(self, reason, request_ctx):
        """
        @method AccessGuardService.refuse
        @story US-SEC01-001
        """
        # TODO: step 1: Write the security-log line, the audit entry (best effort) and the counter (uses `SecurityLogService.refusal`, `AuditService.record`, `MetricsService.count_refusal`)
        # TODO: step 2: A failure of the log or audit write never turns a refusal into an allow
        raise NotImplementedError

