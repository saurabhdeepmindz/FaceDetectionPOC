"""
@file     config/tenants.py
@module   Tenant administration
@description
  TenantSettings.
  In plain words: the settings of tenant administration in one place: reason length, short code length, usage record months, regions and the starting limit ranges.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/config/tenants.py
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-09
@contract C-PLT01-02
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class TenantSettings:
    """
    @class TenantSettings
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-09
    @contract C-PLT01-02
    In plain words: values the owner may change; each is a suggested value until confirmed (the 12-month usage record is Suggested, P-D5).
    @dependencies none
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-09 | C-PLT01-02
    """

    reason_min: int = 10
    reason_max: int = 500
    short_code_min: int = 2
    short_code_max: int = 8
    usage_retention_months: int = 12
    region_values: tuple[str, ...] = ("ap-south-1",)
    rpm_range: tuple[int, int] = (1, 6000)
    allowance_range: tuple[int, int] = (1, 100_000_000)

    def __post_init__(self) -> None:
        if not 1 <= self.reason_min <= self.reason_max:
            raise ValueError("reason length range is wrong")
        if not 1 <= self.short_code_min <= self.short_code_max <= 40:
            raise ValueError("short code length range is wrong")
        if self.usage_retention_months < 1 or not self.region_values:
            raise ValueError("retention months and regions are needed")
        for low, high in (self.rpm_range, self.allowance_range):
            if not 1 <= low <= high:
                raise ValueError("limit range is wrong")


SETTINGS = TenantSettings()
