"""
@file     libs/usage/repositories/usage_daily/contract.py
@module   Access control
@description
  Platform administrator: every processed check is counted per tenant, day and month.
  In plain words: Platform administrator: every processed check is counted per tenant, day and month. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/libs/usage/repositories/usage_daily/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-001
@subtask  ST-PLT03-001-BE-06
"""

class UsageDailyRepository:
    """
    @class UsageDailyRepository
    @story US-PLT03-001
    @subtask ST-PLT03-001-BE-06
    In plain words: Platform administrator: every processed check is counted per tenant, day and month.
    @dependencies none
    Class RTM: US-PLT03-001 | ST-PLT03-001-BE-06 | no contract
    """

    def add_check(self):
        """
        @method UsageDailyRepository.add_check
        @story US-PLT03-001
        """
        # TODO: steps of UsageDailyRepository.add_check as the LLD slice describes them
        raise NotImplementedError

    def sum_range(self):
        """
        @method UsageDailyRepository.sum_range
        @story US-PLT03-001
        """
        # TODO: steps of UsageDailyRepository.sum_range as the LLD slice describes them
        raise NotImplementedError

    def sum_month(self):
        """
        @method UsageDailyRepository.sum_month
        @story US-PLT03-001
        """
        # TODO: steps of UsageDailyRepository.sum_month as the LLD slice describes them
        raise NotImplementedError

