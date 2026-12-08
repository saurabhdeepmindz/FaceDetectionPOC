"""
@file     apps/admin_api/dependencies/role_dependency.py
@module   Access control
@description
  console guard: the permission is named on the route itself.
  In plain words: console guard: the permission is named on the route itself.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/dependencies/role_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-003
@subtask  ST-SEC01-003-BE-03
@owasp A01 AC-SEC-PLT-03
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from libs.common import ForbiddenException, PermissionCode, Principal, UnauthorizedException


class RoleDependency:
    """
    @class RoleDependency
    @story US-SEC01-003
    @subtask ST-SEC01-003-BE-03
    @owasp A01 AC-SEC-PLT-03
    In plain words: require(permission) gives the guard for one route; a role without it is refused on the route itself.
    @dependencies RolePermissionPolicy (injected)
    Class RTM: US-SEC01-003 | ST-SEC01-003-BE-03 | no contract | A01 AC-SEC-PLT-03
    """

    def __init__(self, policy: Any) -> None:
        self._policy = policy

    def require(self, permission: PermissionCode) -> Callable[[Principal | None], Principal]:
        """
        @method RoleDependency.require
        @story US-SEC01-003
        """
        if not isinstance(permission, PermissionCode):
            raise TypeError("permission must be a PermissionCode")

        def guard(principal: Principal | None) -> Principal:
            if principal is None:
                raise UnauthorizedException("no principal")
            if not principal.is_user() or principal.role is None:
                raise ForbiddenException("not a console user with a role")
            self._policy.require(principal.role, permission)
            return principal

        return guard
