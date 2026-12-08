"""
@file     apps/admin_api/dependencies/admin_tenant_dependency.py
@module   Access control
@description
  console guard: makes the tenant scope from the session and the tenant in the route (DR-20).
  In plain words: console guard: makes the tenant scope from the session and the tenant in the route (DR-20).
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/dependencies/admin_tenant_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-04
"""

from __future__ import annotations

from typing import Any

from libs.common import ForbiddenException, IdentifierPolicy, Principal, TenantScope, UnauthorizedException


class AdminTenantDependency:
    """
    @class AdminTenantDependency
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-04
    In plain words: turns the session and the route tenant into a TenantScope; the tenant never comes from a body.
    @dependencies TenantScopeService (injected), IdentifierPolicy
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-04 | no contract
    """

    def __init__(self, scope_service: Any, identifier_policy: IdentifierPolicy | None = None) -> None:
        self._scope_service = scope_service
        self._identifiers = identifier_policy or IdentifierPolicy()

    def __call__(self, principal: Principal | None, tenant_id_from_route: str | None) -> TenantScope:
        """
        @method AdminTenantDependency.__call__
        @story US-SEC01-002
        DR-20: platform session on a tenant route (and the reverse) is refused by TenantScopeService.
        """
        if principal is None:
            raise UnauthorizedException("no principal")
        if tenant_id_from_route is not None:
            self._identifiers.require(tenant_id_from_route)
        scope = self._scope_service.scope_for(principal, tenant_id_from_route)
        if not isinstance(scope, TenantScope):
            raise ForbiddenException("no scope")
        return scope
