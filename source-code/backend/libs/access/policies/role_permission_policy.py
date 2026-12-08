"""
@file     libs/access/policies/role_permission_policy.py
@module   Access control
@description
  Access control: hidden buttons are refused on direct calls.
  In plain words: Access control: hidden buttons are refused on direct calls. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/policies/role_permission_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-003, US-SEC01-004
@subtask  ST-SEC01-003-BE-02
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from libs.common import ForbiddenException, PermissionCode, RoleCode

P = PermissionCode
READ_ONLY_ROLES = frozenset({RoleCode.PLATFORM_SUPPORT, RoleCode.VIEWER})
PLATFORM_PREFIXES = ("tenants.", "platform.")  # DR-20: platform roles hold no tenant-data permission

# Starter matrix; every epic adds the rows for the permission codes it introduces.
DEFAULT_MATRIX: dict[RoleCode, frozenset[PermissionCode]] = {
    RoleCode.PLATFORM_SUPER_ADMIN: frozenset({P.TENANTS_READ, P.TENANTS_MANAGE}),
    RoleCode.PLATFORM_SUPPORT: frozenset({P.TENANTS_READ}),
    RoleCode.TENANT_ADMIN: frozenset({P.SITES_READ, P.SITES_MANAGE, P.USERS_READ, P.USERS_MANAGE}),
    RoleCode.VIEWER: frozenset({P.SITES_READ, P.USERS_READ}),
}


def _check_matrix(matrix: Mapping[RoleCode, frozenset[PermissionCode]]) -> None:
    for role, held in matrix.items():
        if role in READ_ONLY_ROLES and any(not p.value.endswith(".read") for p in held):
            raise ValueError("Platform Support and Viewer may hold read permissions only")
        if role.is_platform() and any(not p.value.startswith(PLATFORM_PREFIXES) for p in held):
            raise ValueError("platform roles may not hold tenant-data permissions (DR-20)")


class RolePermissionPolicy:
    """
    @class RolePermissionPolicy
    @story US-SEC01-003, US-SEC01-004
    @subtask ST-SEC01-003-BE-02
    @owasp A01 AC-SEC-PLT-03
    In plain words: the role matrix; a role check on the route itself, so a hidden button is not the only protection.
    @dependencies ForbiddenException, PermissionCode, RoleCode
    Class RTM: US-SEC01-003, US-SEC01-004 | ST-SEC01-003-BE-02 | no contract | A01 AC-SEC-PLT-03
    """

    def __init__(self, matrix: Mapping[RoleCode, frozenset[PermissionCode]] | None = None) -> None:
        loaded = dict(DEFAULT_MATRIX if matrix is None else matrix)
        _check_matrix(loaded)
        self._matrix = loaded

    def allows(self, role: Any, permission: Any) -> bool:
        """
        @method RolePermissionPolicy.allows
        @story US-SEC01-003, US-SEC01-004
        True only when the role is known, the permission is known and the matrix lists it; never raises.
        """
        known_role = self._role(role)
        known_permission = self._permission(permission)
        if known_role is None or known_permission is None:
            return False
        return known_permission in self._matrix.get(known_role, frozenset())

    def require(self, role: Any, permission: Any) -> None:
        """
        @method RolePermissionPolicy.require
        @story US-SEC01-003, US-SEC01-004
        Looks the role up in the matrix; an unknown role or permission, or a missing entry, is refused (403).
        """
        if not self.allows(role, permission):
            raise ForbiddenException("role_without_permission")

    def permissions_for(self, role: Any) -> frozenset[PermissionCode]:
        """
        @method RolePermissionPolicy.permissions_for
        @story US-SEC01-003, US-SEC01-004
        What the role holds now (empty for an unknown role). Read at every call, so a role change applies at once.
        """
        known_role = self._role(role)
        return frozenset() if known_role is None else frozenset(self._matrix.get(known_role, frozenset()))

    @staticmethod
    def _role(role: Any) -> RoleCode | None:
        if isinstance(role, bool) or not isinstance(role, int):
            return None
        try:
            return RoleCode(role)
        except ValueError:
            return None

    @staticmethod
    def _permission(permission: Any) -> PermissionCode | None:
        if not isinstance(permission, str):
            return None
        try:
            return PermissionCode(permission)
        except ValueError:
            return None
