"""
@file     libs/accounts/enums/test_admin_role_enum.py
@module   Access control
@description  Tests of AdminRole and AccountState.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-10
"""
from libs.accounts.enums.admin_role_enum import AccountState, AdminRole
from libs.common import RoleCode


class TestAdminRoleEnum:
    def test_role_ids_match_the_guard_roles(self):
        """@tc TC-LGN01-001-P01"""
        assert [r.value for r in AdminRole] == [10001, 10002, 20001, 20002]
        assert AdminRole.TENANT_VIEWER.value == RoleCode.VIEWER.value

    def test_platform_roles_have_no_tenant(self):
        """@tc TC-LGN01-001-J01"""
        assert AdminRole.PLATFORM_SUPPORT.is_platform() and not AdminRole.TENANT_ADMIN.is_platform()

    def test_account_states(self):
        """@tc TC-LGN01-001-P01"""
        assert {s.value for s in AccountState} == {"invited", "active", "locked", "disabled"}
