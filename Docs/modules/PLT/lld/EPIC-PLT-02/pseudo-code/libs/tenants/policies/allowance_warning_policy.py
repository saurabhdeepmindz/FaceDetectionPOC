"""
@file     libs/tenants/policies/allowance_warning_policy.py
@module   Audit and logging
@description
  Tenant administrator is warned when 80% of the monthly allowance is used.
  In plain words: Tenant administrator is warned when 80% of the monthly allowance is used. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/libs/tenants/policies/allowance_warning_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-008
@subtask  ST-PLT02-008-BE-03
"""

class AllowanceWarningPolicy:
    """
    @class AllowanceWarningPolicy
    @story US-PLT02-008
    @subtask ST-PLT02-008-BE-03
    In plain words: Tenant administrator is warned when 80% of the monthly allowance is used.
    @dependencies none
    Class RTM: US-PLT02-008 | ST-PLT02-008-BE-03 | no contract
    """

    def is_near(self):
        """
        @method AllowanceWarningPolicy.is_near
        @story US-PLT02-008
        """
        # TODO: steps of AllowanceWarningPolicy.is_near as the LLD slice describes them
        raise NotImplementedError

    def should_warn(self):
        """
        @method AllowanceWarningPolicy.should_warn
        @story US-PLT02-008
        """
        # TODO: steps of AllowanceWarningPolicy.should_warn as the LLD slice describes them
        raise NotImplementedError

