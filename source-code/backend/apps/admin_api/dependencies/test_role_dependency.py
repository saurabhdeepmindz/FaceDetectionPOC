"""
@file     apps/admin_api/dependencies/test_role_dependency.py
@module   Access control
@description
  unit tests of RoleDependency.
  In plain words: unit tests of RoleDependency.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/dependencies/test_role_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-003
@subtask  ST-SEC01-003-BE-03
"""

import pytest

from apps.admin_api.dependencies.role_dependency import RoleDependency
from libs.common import ForbiddenException, PermissionCode, Principal, RoleCode, UnauthorizedException


class FakePolicy:
    """Stand-in for RolePermissionPolicy: allows only the pairs it was given."""

    def __init__(self, allowed=(), error=None):
        self.allowed = set(allowed)
        self.error = error
        self.calls = []

    def require(self, role, permission):
        self.calls.append((role, permission))
        if self.error:
            raise self.error
        if (role, permission) not in self.allowed:
            raise ForbiddenException()


def _user(role=RoleCode.TENANT_ADMIN):
    return Principal(kind="user", subject_id="u-1", tenant_id="t-1", role=role)


class TestRoleDependency:
    """
    @class TestRoleDependency
    @story US-SEC01-003
    @subtask ST-SEC01-003-BE-03
    In plain words: the tests of the route guard that names its permission on the route itself.
    """

    def test_allowed_role_passes_and_principal_is_returned(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: a role that holds the permission passes and the route gets the caller back.
        """
        perm = PermissionCode.SITES_MANAGE
        guard = RoleDependency(FakePolicy({(RoleCode.TENANT_ADMIN, perm)})).require(perm)
        principal = _user()
        assert guard(principal) is principal

    def test_role_without_permission_is_forbidden(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: a Viewer calling a manage route directly is refused with 403.
        """
        guard = RoleDependency(FakePolicy()).require(PermissionCode.SITES_MANAGE)
        with pytest.raises(ForbiddenException):
            guard(_user(RoleCode.VIEWER))

    def test_no_principal_is_unauthorized(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: no session at all is 401 and the policy is not asked.
        """
        policy = FakePolicy()
        guard = RoleDependency(policy).require(PermissionCode.SITES_MANAGE)
        with pytest.raises(UnauthorizedException):
            guard(None)
        assert policy.calls == []

    def test_key_principal_cannot_use_console_route(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: a device API key is never accepted on a role guarded console route.
        """
        key = Principal(kind="key", subject_id="k-1", tenant_id="t-1")
        guard = RoleDependency(FakePolicy()).require(PermissionCode.SITES_MANAGE)
        with pytest.raises(ForbiddenException):
            guard(key)

    def test_user_without_role_is_forbidden(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: a user whose role is missing gets no access (no allow by default).
        """
        user = Principal(kind="user", subject_id="u-1", tenant_id="t-1", role=None)
        guard = RoleDependency(FakePolicy()).require(PermissionCode.SITES_MANAGE)
        with pytest.raises(ForbiddenException):
            guard(user)

    @pytest.mark.parametrize("bad", ["sites.manage", None, 5])
    def test_permission_must_be_a_permission_code(self, bad):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: a route declared with a made-up permission fails when the route is built, not later.
        """
        with pytest.raises(TypeError):
            RoleDependency(FakePolicy()).require(bad)

    def test_policy_error_is_not_turned_into_allow(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: if the permission lookup breaks, the error comes out and the caller is never let through.
        """
        guard = RoleDependency(FakePolicy(error=RuntimeError("lookup failed"))).require(PermissionCode.SITES_MANAGE)
        with pytest.raises(RuntimeError):
            guard(_user())

    def test_each_guard_remembers_its_own_permission(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: two routes with two permissions do not share state.
        """
        policy = FakePolicy({(RoleCode.VIEWER, PermissionCode.SITES_READ)})
        dep = RoleDependency(policy)
        read, manage = dep.require(PermissionCode.SITES_READ), dep.require(PermissionCode.SITES_MANAGE)
        read(_user(RoleCode.VIEWER))
        with pytest.raises(ForbiddenException):
            manage(_user(RoleCode.VIEWER))
