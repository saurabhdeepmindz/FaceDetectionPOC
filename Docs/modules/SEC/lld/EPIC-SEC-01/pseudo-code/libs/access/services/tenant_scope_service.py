"""
@file     libs/access/services/tenant_scope_service.py
@module   Access control
@description
  Access control: tenant scope and record isolation.
  In plain words: Access control: tenant scope and record isolation. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/services/tenant_scope_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-02
"""

class TenantScopeService:
    """
    @class TenantScopeService
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-02
    In plain words: Access control: tenant scope and record isolation.
    @dependencies TenantContextService.bind_platform, TenantScope.for_tenant, TenantScope.require_same_tenant
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-02 | no contract
    """

    def scope_for(self, principal, route_tenant_id=None):
        """
        @method TenantScopeService.scope_for
        @story US-SEC01-002
        """
        # TODO: step 1: Key principal: scope is the key's tenant (uses `TenantScope.for_tenant`)
        # TODO: step 2: Tenant user: scope is the user's tenant; a route tenant that differs is refused and logged (uses `TenantScope.require_same_tenant`)
        # TODO: step 3: Platform role with a tenant in the route: scope is that tenant, the audit entry names it (uses `TenantScope.for_tenant`)
        # TODO: step 4: Platform role with no tenant: `platform_wide` scope, only for routes marked platform (uses `TenantContextService.bind_platform`)
        raise NotImplementedError

