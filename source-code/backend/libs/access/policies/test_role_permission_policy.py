"""
@file     libs/access/policies/test_role_permission_policy.py
@module   Access control
@description
  RolePermissionPolicy.
  In plain words: RolePermissionPolicy. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/policies/test_role_permission_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-003, US-SEC01-004
@subtask  ST-SEC01-003-BE-02
"""

import pytest

from libs.access.policies.role_permission_policy import RolePermissionPolicy
from libs.common import ForbiddenException, PermissionCode, RoleCode

MANAGE = [p for p in PermissionCode if p.value.endswith(".manage")]
READ = [p for p in PermissionCode if p.value.endswith(".read")]
TENANT_DATA = [PermissionCode.SITES_READ, PermissionCode.SITES_MANAGE, PermissionCode.USERS_READ, PermissionCode.USERS_MANAGE]


class TestRolePermissionPolicy:
    """
    @class TestRolePermissionPolicy
    @story US-SEC01-003, US-SEC01-004
    @subtask ST-SEC01-003-BE-02
    In plain words: the tests of the role matrix: who may do what, and that anything unknown is refused.
    """

    @pytest.mark.parametrize("role", [RoleCode.PLATFORM_SUPPORT, RoleCode.VIEWER])
    @pytest.mark.parametrize("permission", MANAGE)
    def test_read_only_roles_are_refused_every_manage_action(self, role, permission):
        """
        @tc TC-SEC01-003-S01
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: Platform Support and Viewer are refused each manage action when it is called directly.
        """
        policy = RolePermissionPolicy()
        assert policy.allows(role, permission) is False
        with pytest.raises(ForbiddenException):
            policy.require(role, permission)

    def test_tenant_admin_manages_tenant_data(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: the Tenant Administrator holds the read and manage permissions of the tenant's data.
        """
        policy = RolePermissionPolicy()
        for permission in TENANT_DATA:
            policy.require(RoleCode.TENANT_ADMIN, permission)

    def test_viewer_reads_lists_only(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: DR-20: the Viewer reads lists and holds no other permission.
        """
        held = RolePermissionPolicy().permissions_for(RoleCode.VIEWER)
        assert held and all(p.value.endswith(".read") for p in held)

    @pytest.mark.parametrize("role", [RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT])
    @pytest.mark.parametrize("permission", TENANT_DATA)
    def test_platform_roles_hold_no_tenant_data_permission(self, role, permission):
        """
        @tc TC-SEC01-003-S01
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: DR-20: the two platform roles are refused every tenant-data permission.
        """
        assert RolePermissionPolicy().allows(role, permission) is False

    def test_support_holds_read_permissions_only(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: Platform Support holds read permissions only.
        """
        held = RolePermissionPolicy().permissions_for(RoleCode.PLATFORM_SUPPORT)
        assert held and all(p.value.endswith(".read") for p in held)

    @pytest.mark.parametrize("role", [None, 0, 99999, "10001", "TENANT_ADMIN", object()])
    def test_unknown_role_is_refused(self, role):
        """
        @tc TC-SEC01-003-S01
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: no allow by default: an unknown role gets nothing.
        """
        policy = RolePermissionPolicy()
        assert policy.allows(role, PermissionCode.SITES_READ) is False
        assert policy.permissions_for(role) == frozenset()
        with pytest.raises(ForbiddenException):
            policy.require(role, PermissionCode.SITES_READ)

    @pytest.mark.parametrize("permission", [None, "", "sites.delete", "SITES.READ", 5])
    def test_unknown_permission_is_refused(self, permission):
        """
        @tc TC-SEC01-003-S01
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: a permission that is not in the list is refused for every role, even the widest.
        """
        policy = RolePermissionPolicy()
        for role in RoleCode:
            assert policy.allows(role, permission) is False
        with pytest.raises(ForbiddenException):
            policy.require(RoleCode.TENANT_ADMIN, permission)

    def test_plain_role_number_works_like_the_role_code(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: a role read from the database as its number is looked up the same way.
        """
        assert RolePermissionPolicy().allows(20001, PermissionCode.SITES_MANAGE) is True

    def test_a_role_without_a_row_in_the_matrix_gets_nothing(self):
        """
        @tc TC-SEC01-003-S01
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: a known role that has no matrix row is refused, not allowed.
        """
        policy = RolePermissionPolicy(matrix={RoleCode.TENANT_ADMIN: frozenset({PermissionCode.SITES_READ})})
        assert policy.allows(RoleCode.VIEWER, PermissionCode.SITES_READ) is False

    def test_refusal_names_no_reason_to_the_caller(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: the 403 carries the fixed message; the reason is only for the log.
        """
        with pytest.raises(ForbiddenException) as caught:
            RolePermissionPolicy().require(RoleCode.VIEWER, PermissionCode.SITES_MANAGE)
        assert caught.value.http_status == 403
        assert PermissionCode.SITES_MANAGE.value not in str(caught.value)

    def test_matrix_that_gives_a_read_only_role_a_write_is_refused_at_start(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: a matrix row that lets Support or Viewer manage anything cannot even be loaded.
        """
        with pytest.raises(ValueError):
            RolePermissionPolicy(matrix={RoleCode.VIEWER: frozenset({PermissionCode.SITES_MANAGE})})

    def test_matrix_that_gives_a_platform_role_tenant_data_is_refused_at_start(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: DR-20 is enforced when the matrix loads: platform roles cannot hold tenant-data rights.
        """
        with pytest.raises(ValueError):
            RolePermissionPolicy(matrix={RoleCode.PLATFORM_SUPER_ADMIN: frozenset({PermissionCode.SITES_READ})})

    def test_permissions_for_is_a_copy(self):
        """
        @tc -
        @story US-SEC01-004
        @ac AC-SEC01-004-01
        In plain words: the result cannot be used to widen a role (a frozen set).
        """
        held = RolePermissionPolicy().permissions_for(RoleCode.VIEWER)
        assert isinstance(held, frozenset)

    def test_role_change_applies_on_the_next_call(self):
        """
        @tc -
        @story US-SEC01-004
        @ac AC-SEC01-004-01
        In plain words: nothing is cached per user: the same policy gives the new answer as soon as the role differs.
        """
        policy = RolePermissionPolicy()
        assert policy.allows(RoleCode.VIEWER, PermissionCode.USERS_MANAGE) is False
        assert policy.allows(RoleCode.TENANT_ADMIN, PermissionCode.USERS_MANAGE) is True
