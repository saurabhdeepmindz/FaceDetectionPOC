"""
@file     libs/usage/services/usage_rollup_service.py
@module   Input handling
@description
  Platform administrator: usage counts are rolled up and can be rebuilt.
  In plain words: Platform administrator: usage counts are rolled up and can be rebuilt. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/libs/usage/services/usage_rollup_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-002
@subtask  ST-PLT03-002-BE-03
"""

class UsageRollupService:
    """
    @class UsageRollupService
    @story US-PLT03-002
    @subtask ST-PLT03-002-BE-03
    In plain words: Platform administrator: usage counts are rolled up and can be rebuilt.
    @dependencies none
    Class RTM: US-PLT03-002 | ST-PLT03-002-BE-03 | no contract
    """

    def roll_up(self):
        """
        @method UsageRollupService.roll_up
        @story US-PLT03-002
        """
        # TODO: step 1: Read last good complete_up_to (uses UsageRollupStateRepository.read)
        # TODO: step 2: Find months with daily rows touched since then (uses UsageDailyRepository.sum_range)
        # TODO: step 3: For each month, lock the monthly row (uses UsageMonthlyRepository.lock_month)
        # TODO: step 4: Sum the daily rows of the month and set the monthly figures (uses UsageDailyRepository.sum_month, UsageMonthlyRepository.set_month)
        # TODO: step 5: Write the new complete_up_to in the same transaction (uses UsageRollupStateRepository.write)
        # TODO: step 6: rebuild_month: recompute one month from the daily rows (and the check log for the last 3 months through a read port when EPIC-API-06 exists) (uses UsageRollupService.reconcile_month)
        raise NotImplementedError

    def reconcile_month(self):
        """
        @method UsageRollupService.reconcile_month
        @story US-PLT03-002
        """
        # TODO: steps of UsageRollupService.reconcile_month as the LLD slice describes them
        raise NotImplementedError

    def rebuild_month(self):
        """
        @method UsageRollupService.rebuild_month
        @story US-PLT03-002
        """
        # TODO: steps of UsageRollupService.rebuild_month as the LLD slice describes them
        raise NotImplementedError

