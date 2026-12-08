"""
@file     libs/tenants/policies/allowance_warning_policy.py
@module   Tenant limits
@description
  AllowanceWarningPolicy.
  In plain words: the 80 per cent rule in whole numbers, so no rounding can move the line.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-008
@subtask  ST-PLT02-008-BE-03
"""
WARN_PERCENT = 80


class AllowanceWarningPolicy:
    """
    @class AllowanceWarningPolicy
    @story US-PLT02-008
    @subtask ST-PLT02-008-BE-03
    In plain words: `is_due(used, allowance)` is true from 80 per cent of the allowance; `percent(used, allowance)` is the whole per cent used (not capped).
    @dependencies none
    Class RTM: US-PLT02-008 | ST-PLT02-008-BE-03 | no contract
    """

    def __init__(self, warn_percent: int = WARN_PERCENT) -> None:
        if isinstance(warn_percent, bool) or not isinstance(warn_percent, int) or not 1 <= warn_percent <= 100:
            raise ValueError("the warning line is a whole number from 1 to 100")
        self._percent = warn_percent

    def is_due(self, used: int, allowance: int) -> bool:
        return allowance > 0 and used * 100 >= allowance * self._percent

    @staticmethod
    def percent(used: int, allowance: int) -> int:
        return 0 if allowance <= 0 else (used * 100) // allowance
