"""
@file     libs/database/services/tenant_scoped_query_service.py
@module   Access control
@description
  adds the tenant filter and refuses a missing scope.
  In plain words: adds the tenant filter and refuses a missing scope. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/database/services/tenant_scoped_query_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-05
"""

class TenantScopedQueryService:
    """
    @class TenantScopedQueryService
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-05
    @owasp A01 AC-SEC-PLT-02
    In plain words: adds the tenant filter and refuses a missing scope.
    @dependencies IdentifierPolicy, TenantContextService.bind, TenantScope
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-05 | no contract | A01 AC-SEC-PLT-02
    """

    def apply(self, statement, model, scope):
        """
        @method TenantScopedQueryService.apply
        @story US-SEC01-002
        """
        # TODO: step 1: Add `tenant_id = :tenant` to the statement; refuse a call without a scope (uses `TenantScope`)
        # TODO: step 2: The service has set `app.tenant_id` for row-level security, the second lock (uses `TenantContextService.bind`)
        # TODO: step 1: `extra=forbid`, text trimmed, control characters refused, maximum length on every string (uses pydantic)
        # TODO: step 2: Path and body identifiers use `IdentifierPolicy.require` (uses `IdentifierPolicy`)
        raise NotImplementedError

