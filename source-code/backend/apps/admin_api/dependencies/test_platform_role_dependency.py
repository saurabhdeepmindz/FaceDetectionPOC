"""
@file     apps/admin_api/dependencies/test_platform_role_dependency.py
@module   Tenant administration
@description
  Tests of the platform roles guard.
  In plain words: who passes, who is refused, and the audit hook.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-02
"""
import pytest

from apps.admin_api.dependencies.platform_role_dependency import PlatformRoleDependency
from libs.access import RolePermissionPolicy
from libs.common import ForbiddenException, Principal, RoleCode, UnauthorizedException


def user(role):
    return Principal(kind="user", subject_id="u1", tenant_id=None, role=role)


def guard(seen=None):
    return PlatformRoleDependency(RolePermissionPolicy(), (lambda p, w: seen.append((p.subject_id, w))) if seen is not None else None)


class TestPlatformRoleDependency:
    def test_both_platform_roles_may_read(self):
        """@tc TC-PLT01-001-J03"""
        g = guard()
        for role in (RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT):
            assert g.require_platform_read(user(role)).role == role

    def test_tenant_roles_may_not_read_the_platform_list(self):
        """@tc TC-PLT01-001-P03"""
        g = guard()
        for role in (RoleCode.TENANT_ADMIN, RoleCode.VIEWER):
            with pytest.raises(ForbiddenException):
                g.require_platform_read(user(role))

    def test_only_the_super_administrator_may_manage(self):
        """@tc TC-PLT01-002-S01"""
        g = guard()
        assert g.require_super_admin(user(RoleCode.PLATFORM_SUPER_ADMIN)).role == RoleCode.PLATFORM_SUPER_ADMIN
        for role in (RoleCode.PLATFORM_SUPPORT, RoleCode.TENANT_ADMIN, RoleCode.VIEWER):
            with pytest.raises(ForbiddenException):
                g.require_super_admin(user(role))

    def test_a_refusal_is_reported_before_it_is_raised(self):
        """@tc TC-PLT01-002-S01"""
        seen = []
        with pytest.raises(ForbiddenException):
            guard(seen).require_super_admin(user(RoleCode.PLATFORM_SUPPORT))
        assert seen == [("u1", "tenants.manage")]

    def test_a_failing_audit_hook_does_not_stop_the_refusal(self):
        """@tc TC-PLT01-002-S01"""
        def broken(principal, what):
            raise RuntimeError("audit store down")
        with pytest.raises(ForbiddenException):
            PlatformRoleDependency(RolePermissionPolicy(), broken).require_super_admin(user(RoleCode.VIEWER))

    def test_no_principal_is_unauthorized_and_a_key_is_refused(self):
        """@tc TC-PLT01-001-P03"""
        g = guard()
        with pytest.raises(UnauthorizedException):
            g.require_platform_read(None)
        with pytest.raises(ForbiddenException):
            g.require_platform_read(Principal(kind="key", subject_id="k1", tenant_id="t", scopes=frozenset({"x"})))

    def test_an_unknown_role_is_refused(self):
        """@tc TC-PLT01-001-P03"""
        with pytest.raises(ForbiddenException):
            guard().require_super_admin(user(99999))
