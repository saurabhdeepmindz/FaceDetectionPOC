"""
@file     libs/usage/services/usage_query_service.py
@module   Access control
@description
  Read the tenant's usage: meter figures and checks per day.
  In plain words: Read the tenant's usage: meter figures and checks per day. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@lld-file docs/modules/TEN/lld/EPIC-TEN-08/LLD-EPIC-TEN-08-tenant-usage-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-08/pseudo-code/libs/usage/services/usage_query_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-08
@contract C-TEN08-01
"""

class UsageQueryService:
    """
    @class UsageQueryService
    @story US-TEN08-001
    @subtask ST-TEN08-001-BE-08
    @contract C-TEN08-01
    In plain words: Read the tenant's usage: meter figures and checks per day.
    @dependencies AllowanceReaderPort.allowance_for, AllowanceWarningPort.is_warning, IstDayService.today, UsageDailyRepository.list_days, UsageMonthlyRepository.get_month, UsagePeriodService.resolve
    Class RTM: US-TEN08-001 | ST-TEN08-001-BE-08 | C-TEN08-01
    """

    def read_usage(self):
        """
        @method UsageQueryService.read_usage
        @story US-TEN08-001
        """
        # TODO: step 1: Resolve the period (default: the current IST month); refuse a bad period with the field name. (uses `UsagePeriodService.resolve`, `IstDayService.today`)
        # TODO: step 2: Read the allowance of the tenant (a change by the platform administrator shows at the next call). (uses `AllowanceReaderPort.allowance_for`)
        # TODO: step 3: Read the month row and the day rows of the tenant only (row-level security is the second lock). (uses `UsageMonthlyRepository.get_month`, `UsageDailyRepository.list_days`)
        # TODO: step 4: Fill days with no check with zeros so the table has no gaps (Suggested; epic 9d to be decided). (uses `UsageQueryService._fill_gaps`)
        # TODO: step 5: Compute `share_percent` (whole percent, 62 for 186,400 of 300,000), `limit_reached` (true at or above the allowance, share shown as 100) and `empty` (no row at all). (uses `UsageQueryService.read_usage`)
        # TODO: step 6: Ask the warning port; the stand-in answers none until EPIC-PLT-02 exists. (uses `AllowanceWarningPort.is_warning`)
        # TODO: step 7: Return the view (dates and counts only).
        raise NotImplementedError

    def list_days(self):
        """
        @method UsageQueryService.list_days
        @story US-TEN08-001
        """
        # TODO: steps of UsageQueryService.list_days as the LLD slice describes them
        raise NotImplementedError

    def _fill_gaps(self):
        """
        @method UsageQueryService._fill_gaps
        @story US-TEN08-001
        """
        # TODO: steps of UsageQueryService._fill_gaps as the LLD slice describes them
        raise NotImplementedError

