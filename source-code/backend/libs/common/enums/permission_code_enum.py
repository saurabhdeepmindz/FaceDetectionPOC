"""
@file     libs/common/enums/permission_code_enum.py
@module   Access control
@description
  one member per protected action; each epic adds its own.
  In plain words: one member per protected action; each epic adds its own.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/enums/permission_code_enum.py
@lld-synced v0.1
@status   built
@story    US-SEC01-003
@subtask  ST-SEC01-003-BE-01
"""

from enum import StrEnum


class PermissionCode(StrEnum):
    """
    @class PermissionCode
    @story US-SEC01-003
    @subtask ST-SEC01-003-BE-01
    In plain words: one member per protected action. Starter set; every epic adds the members it needs.
    @dependencies none
    Class RTM: US-SEC01-003 | ST-SEC01-003-BE-01 | no contract
    """

    SITES_READ = "sites.read"
    SITES_MANAGE = "sites.manage"
    USERS_READ = "users.read"
    USERS_MANAGE = "users.manage"
    TENANTS_READ = "tenants.read"
    TENANTS_MANAGE = "tenants.manage"
