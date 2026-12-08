"""
@file     libs/common/enums/test_role_permission_enums.py
@module   Access control
@description
  unit tests of RoleCode and PermissionCode.
  In plain words: unit tests of RoleCode and PermissionCode.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/enums/test_role_permission_enums.py
@lld-synced v0.1
@status   built
@story    US-SEC01-003
@subtask  ST-SEC01-003-BE-01
"""

import pytest

from libs.common.enums.permission_code_enum import PermissionCode
from libs.common.enums.role_code_enum import RoleCode


class TestRolePermissionEnums:
    """
    @class TestRolePermissionEnums
    @story US-SEC01-003
    @subtask ST-SEC01-003-BE-01
    In plain words: the tests of the four role codes and the permission codes.
    """

    def test_four_roles_with_fixed_numbers(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: the roles are exactly Super Administrator, Support, Tenant Administrator and Viewer.
        """
        assert {r.value for r in RoleCode} == {10001, 10002, 20001, 20002}

    @pytest.mark.parametrize(("role", "platform"), [(10001, True), (10002, True), (20001, False), (20002, False)])
    def test_is_platform(self, role, platform):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: roles 1xxxx are platform roles and 2xxxx are tenant roles.
        """
        assert RoleCode(role).is_platform() is platform

    @pytest.mark.parametrize("bad", [0, 10003, 30001, "10001", None])
    def test_unknown_role_number_is_refused(self, bad):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: a role number that is not in the list cannot be turned into a role.
        """
        with pytest.raises(ValueError):
            RoleCode(bad)

    def test_permission_codes_are_unique_text_values(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: each protected action has one permission code, and no two share a value.
        """
        values = [p.value for p in PermissionCode]
        assert len(values) == len(set(values)) > 0
        assert all(isinstance(v, str) and v for v in values)

    def test_unknown_permission_is_refused(self):
        """
        @tc -
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: a made-up permission name cannot be turned into a permission.
        """
        with pytest.raises(ValueError):
            PermissionCode("everything.allowed")
