"""
@file     libs/common/enums/role_code_enum.py
@module   Access control
@description
  the four role codes; platform roles are 1xxxx, tenant roles 2xxxx.
  In plain words: the four role codes; platform roles are 1xxxx, tenant roles 2xxxx.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/enums/role_code_enum.py
@lld-synced v0.1
@status   built
@story    US-SEC01-003
@subtask  ST-SEC01-003-BE-01
"""

from enum import IntEnum


class RoleCode(IntEnum):
    """
    @class RoleCode
    @story US-SEC01-003
    @subtask ST-SEC01-003-BE-01
    In plain words: Platform Super Administrator, Platform Support, Tenant Administrator and Viewer.
    @dependencies none
    Class RTM: US-SEC01-003 | ST-SEC01-003-BE-01 | no contract
    """

    PLATFORM_SUPER_ADMIN = 10001
    PLATFORM_SUPPORT = 10002
    TENANT_ADMIN = 20001
    VIEWER = 20002

    def is_platform(self) -> bool:
        """
        @method RoleCode.is_platform
        @story US-SEC01-003
        """
        return self in (RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT)
