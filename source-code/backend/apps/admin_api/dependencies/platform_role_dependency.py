"""
@file     apps/admin_api/dependencies/platform_role_dependency.py
@module   Tenant administration
@description
  Platform roles guard.
  In plain words: read guard for both platform roles, manage guard for the Super Administrator only; a refusal is reported for the audit log and then raised.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/apps/admin_api/dependencies/platform_role_dependency.py
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-02
@contract C-PLT01-01
"""
from collections.abc import Callable
from typing import Any

from libs.common import ForbiddenException, PermissionCode, Principal, UnauthorizedException

Refused = Callable[[Principal, str], None]


class PlatformRoleDependency:
    """
    @class PlatformRoleDependency
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-02
    @contract C-PLT01-01
    @owasp A01 AC-SEC-PLT-05-01
    @owasp A01 AC-SEC-PLT-04-01
    In plain words: `require_platform_read` lets the two platform roles read tenants; `require_super_admin` lets only the Platform Super Administrator create,
    suspend, reactivate or offboard. Any other caller is refused on the server; `on_refused` (the audit hook) is told who tried what, before the refusal is raised.
    The buttons being hidden on the screen is not the control; this is.
    @dependencies RolePermissionPolicy (injected), Principal
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-02 | C-PLT01-01 | A01 AC-SEC-PLT-05-01; A01 AC-SEC-PLT-04-01
    """

    def __init__(self, policy: Any, on_refused: Refused | None = None) -> None:
        self._policy = policy
        self._on_refused = on_refused

    def require_platform_read(self, principal: Principal | None) -> Principal:
        """@method PlatformRoleDependency.require_platform_read  Super Administrator and Support may read tenants."""
        return self._require(principal, PermissionCode.TENANTS_READ)

    def require_super_admin(self, principal: Principal | None) -> Principal:
        """@method PlatformRoleDependency.require_super_admin  Only the Super Administrator may change tenants."""
        return self._require(principal, PermissionCode.TENANTS_MANAGE)

    def _require(self, principal: Principal | None, permission: PermissionCode) -> Principal:
        if principal is None:
            raise UnauthorizedException("no principal")
        allowed = principal.is_user() and principal.role is not None and self._policy.allows(principal.role, permission)
        if not allowed:
            self._report(principal, permission.value)
            raise ForbiddenException("not allowed")
        return principal

    def _report(self, principal: Principal, what: str) -> None:
        if self._on_refused is None:
            return
        try:
            self._on_refused(principal, what)
        except Exception:  # the refusal must be raised even when the audit hook fails  # noqa: BLE001, S110
            pass
