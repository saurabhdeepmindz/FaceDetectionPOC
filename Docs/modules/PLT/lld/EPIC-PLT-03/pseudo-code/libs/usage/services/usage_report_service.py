"""
@file     libs/usage/services/usage_report_service.py
@module   Session and credentials
@description
  Platform administrator: usage per tenant for a period, by outcome.
  In plain words: Platform administrator: usage per tenant for a period, by outcome. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/libs/usage/services/usage_report_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-003
@subtask  ST-PLT03-003-BE-08
@contract C-PLT03-01
"""

class UsageReportService:
    """
    @class UsageReportService
    @story US-PLT03-003
    @subtask ST-PLT03-003-BE-08
    @contract C-PLT03-01
    In plain words: Platform administrator: usage per tenant for a period, by outcome.
    @dependencies none
    Class RTM: US-PLT03-003 | ST-PLT03-003-BE-08 | C-PLT03-01
    """

    def build_report(self):
        """
        @method UsageReportService.build_report
        @story US-PLT03-003
        """
        # TODO: step 1: Guard: platform role only; tenant credentials refused and the refusal audited (uses Reuse PlatformRoleDependency, RolePermissionPolicy, AuditService (EPIC-SEC-01))
        # TODO: step 2: Validate from, to, tenant, format with the shared validation (uses UsageQuerySchema.validate_filters)
        # TODO: step 3: Check dates and the 24 month limit (uses UsagePeriodPolicy.check)
        # TODO: step 4: Check the tenant code is on the platform list (never put into a query as text) (uses TenantDirectoryPort.list_tenants)
        # TODO: step 5: Read monthly rows for whole months and daily rows for the edges of the period (uses UsageMonthlyRepository.read_range, UsageDailyRepository.sum_range)
        # TODO: step 6: Add zero rows for tenants with no checks; add the total row (uses UsageReportService.build_report)
        # TODO: step 7: Check that the four outcomes add up to checks for each row (uses UsageReportService._check_sums)
        # TODO: step 8: Shape: names, codes, counts, the how-counted text; no price or invoice field (uses UsagePresenter.present_report)
        raise NotImplementedError

    def _check_sums(self):
        """
        @method UsageReportService._check_sums
        @story US-PLT03-003
        """
        # TODO: steps of UsageReportService._check_sums as the LLD slice describes them
        raise NotImplementedError

