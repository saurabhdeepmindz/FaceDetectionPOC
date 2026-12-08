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
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-02
"""

from __future__ import annotations

import contextlib
from typing import Any, NoReturn

from libs.common import ForbiddenException, Principal, RoleCode, TenantScope


class TenantScopeService:
    """
    @class TenantScopeService
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-02
    In plain words: turns who is calling into the one tenant filter of the request; a mismatch is refused and logged.
    @dependencies TenantScope, SecurityLogService.refusal (injected, optional)
    Class RTM: US-SEC01-002 | ST-SEC01-002-BE-02 | no contract
    """

    def __init__(self, security_log: Any = None) -> None:
        self._log = security_log

    def scope_for(self, principal: Principal | None, route_tenant_id: str | None = None) -> TenantScope:
        """
        @method TenantScopeService.scope_for
        @story US-SEC01-002
        Key: the key's tenant. Tenant user: the user's tenant. Platform role (DR-20): refused on a tenant route,
        platform wide scope on a platform route. A route tenant that differs from the caller's is refused and logged.
        """
        if not isinstance(principal, Principal):
            raise ForbiddenException("no principal")
        if principal.is_key():
            return self._tenant_scope(principal, route_tenant_id)
        role = self._role_of(principal)
        if role.is_platform():
            return self._platform_scope(principal, route_tenant_id)
        return self._tenant_scope(principal, route_tenant_id)

    def _tenant_scope(self, principal: Principal, route_tenant_id: str | None) -> TenantScope:
        if not principal.tenant_id:
            self._refuse(principal, "no_tenant")
        if route_tenant_id is not None and route_tenant_id != principal.tenant_id:
            self._refuse(principal, "tenant_mismatch")
        return TenantScope.for_tenant(str(principal.tenant_id), principal.subject_id)

    def _platform_scope(self, principal: Principal, route_tenant_id: str | None) -> TenantScope:
        if route_tenant_id is not None:
            self._refuse(principal, "platform_role_on_tenant_route")
        return TenantScope.platform_wide(principal.subject_id)

    def _role_of(self, principal: Principal) -> RoleCode:
        try:
            return RoleCode(principal.role)  # type: ignore[arg-type]
        except ValueError:
            self._refuse(principal, "unknown_role")

    def _refuse(self, principal: Principal, reason: str) -> NoReturn:
        """Log the refusal (best effort, never loosening it) and raise the 403."""
        if self._log is not None:
            with contextlib.suppress(Exception):  # a broken log must not turn a refusal into an allow
                self._log.refusal({"tenant_id": principal.tenant_id}, reason)
        raise ForbiddenException(reason)
