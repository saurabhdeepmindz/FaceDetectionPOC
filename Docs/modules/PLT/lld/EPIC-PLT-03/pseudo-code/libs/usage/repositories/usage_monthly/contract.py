"""
@file     libs/usage/repositories/usage_monthly/contract.py
@module   Access control
@description
  Platform administrator: every processed check is counted per tenant, day and month.
  In plain words: Platform administrator: every processed check is counted per tenant, day and month. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/libs/usage/repositories/usage_monthly/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-001
@subtask  ST-PLT03-001-BE-08
"""

class UsageMonthlyRepository:
    """
    @class UsageMonthlyRepository
    @story US-PLT03-001
    @subtask ST-PLT03-001-BE-08
    In plain words: Platform administrator: every processed check is counted per tenant, day and month.
    @dependencies none
    Class RTM: US-PLT03-001 | ST-PLT03-001-BE-08 | no contract
    """

    def add_check(self):
        """
        @method UsageMonthlyRepository.add_check
        @story US-PLT03-001
        """
        # TODO: steps of UsageMonthlyRepository.add_check as the LLD slice describes them
        raise NotImplementedError

    def read_range(self):
        """
        @method UsageMonthlyRepository.read_range
        @story US-PLT03-001
        """
        # TODO: steps of UsageMonthlyRepository.read_range as the LLD slice describes them
        raise NotImplementedError

    def lock_month(self):
        """
        @method UsageMonthlyRepository.lock_month
        @story US-PLT03-001
        """
        # TODO: steps of UsageMonthlyRepository.lock_month as the LLD slice describes them
        raise NotImplementedError

    def set_month(self):
        """
        @method UsageMonthlyRepository.set_month
        @story US-PLT03-001
        """
        # TODO: steps of UsageMonthlyRepository.set_month as the LLD slice describes them
        raise NotImplementedError

