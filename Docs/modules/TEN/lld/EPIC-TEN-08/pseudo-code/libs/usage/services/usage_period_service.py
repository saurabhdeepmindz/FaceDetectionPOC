"""
@file     libs/usage/services/usage_period_service.py
@module   Access control
@description
  Read the tenant's usage: meter figures and checks per day.
  In plain words: Read the tenant's usage: meter figures and checks per day. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@lld-file docs/modules/TEN/lld/EPIC-TEN-08/LLD-EPIC-TEN-08-tenant-usage-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-08/pseudo-code/libs/usage/services/usage_period_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-07
@contract C-TEN08-01
"""

class UsagePeriodService:
    """
    @class UsagePeriodService
    @story US-TEN08-001
    @subtask ST-TEN08-001-BE-07
    @contract C-TEN08-01
    In plain words: Read the tenant's usage: meter figures and checks per day.
    @dependencies InvalidPeriodException, IstDayService.today, UsageQuerySchema.check_range
    Class RTM: US-TEN08-001 | ST-TEN08-001-BE-07 | C-TEN08-01
    """

    def resolve(self):
        """
        @method UsagePeriodService.resolve
        @story US-TEN08-001
        """
        # TODO: step 1: `month` and a range (`from`, `to`) are not sent together; a range needs both; `from` is not after `to`. (uses `UsageQuerySchema.check_range`)
        # TODO: step 2: The month is real, not in the future and not older than the day-level data kept (3 months, Annex C.5). (uses `UsagePeriodService.oldest_day`)
        # TODO: step 3: The span is not longer than the data kept; otherwise INVALID_REQUEST naming the field, with the oldest day available. (uses `InvalidPeriodException`)
        # TODO: step 4: Default: the month of today by the one IST day rule. (uses `IstDayService.today`)
        raise NotImplementedError

    def oldest_day(self):
        """
        @method UsagePeriodService.oldest_day
        @story US-TEN08-001
        """
        # TODO: steps of UsagePeriodService.oldest_day as the LLD slice describes them
        raise NotImplementedError

