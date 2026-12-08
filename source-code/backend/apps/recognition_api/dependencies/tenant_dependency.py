"""
@file     apps/recognition_api/dependencies/tenant_dependency.py
@module   Access control
@description
  returns the TenantScope from the verified key.
  In plain words: the tenant of a recognition API call is the tenant of its key, never a value from the request.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/dependencies/tenant_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-03
"""

from __future__ import annotations

from libs.common import ForbiddenException, Principal, TenantScope, UnauthorizedException


class TenantDependency:
    """
    @class TenantDependency
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-03
    In plain words: returns the TenantScope from the key; the tenant never comes from a body or a path.
    @dependencies TenantScope
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-03 | no contract
    """

    def __call__(self, principal: Principal | None) -> TenantScope:
        """
        @method TenantDependency.__call__
        @story US-SEC01-002
        """
        if principal is None:
            raise UnauthorizedException("no principal")
        if not principal.is_key() or not principal.tenant_id:
            raise ForbiddenException("no key tenant")
        return TenantScope.for_tenant(principal.tenant_id, principal.subject_id)
