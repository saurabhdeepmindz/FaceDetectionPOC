"""
@file     libs/accounts/enums/admin_role_enum.py
@module   Access control
@description
  AdminRole and AccountState of the administrator accounts.
  In plain words: the four roles with the ids of RoleCode, and the four account states (invited, active, locked, disabled).
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/enums/admin_role_enum.py
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-10
@contract C-LGN01-01
"""
from enum import IntEnum, StrEnum

from libs.common import RoleCode


class AdminRole(IntEnum):
    """
    @class AdminRole
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-10
    @contract C-LGN01-01
    In plain words: the role ids 10001, 10002, 20001, 20002 (the same numbers as RoleCode, which the guards read).
    @dependencies RoleCode
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-10 | C-LGN01-01
    """

    PLATFORM_SUPER_ADMIN = RoleCode.PLATFORM_SUPER_ADMIN.value
    PLATFORM_SUPPORT = RoleCode.PLATFORM_SUPPORT.value
    TENANT_ADMIN = RoleCode.TENANT_ADMIN.value
    TENANT_VIEWER = RoleCode.VIEWER.value

    def is_platform(self) -> bool:
        """Platform roles have no tenant; tenant roles belong to one."""
        return self in (AdminRole.PLATFORM_SUPER_ADMIN, AdminRole.PLATFORM_SUPPORT)


class AccountState(StrEnum):
    """
    @class AccountState
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-10
    @contract C-LGN01-01
    In plain words: invited (no password yet), active, locked (only an administrator unlocks), or disabled (an administrator switched the account off).
    @dependencies none
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-10 | C-LGN01-01
    """

    INVITED = "invited"
    ACTIVE = "active"
    LOCKED = "locked"
    DISABLED = "disabled"
