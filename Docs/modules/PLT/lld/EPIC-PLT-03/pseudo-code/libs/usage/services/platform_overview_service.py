"""
@file     libs/usage/services/platform_overview_service.py
@module   Configuration and delivery
@description
  ._busiest; ._near_allowance.
  In plain words: ._busiest; ._near_allowance. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/libs/usage/services/platform_overview_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-005
@subtask  ST-PLT03-005-BE-04
@contract C-PLT03-03
"""

class PlatformOverviewService:
    """
    @class PlatformOverviewService
    @story US-PLT03-005
    @subtask ST-PLT03-005-BE-04
    @contract C-PLT03-03
    In plain words: ._busiest; ._near_allowance.
    @dependencies none
    Class RTM: US-PLT03-005 | ST-PLT03-005-BE-04 | C-PLT03-03
    """

    def build_overview(self):
        """
        @method PlatformOverviewService.build_overview
        @story US-PLT03-005
        """
        # TODO: step 1: Guard: platform role, reads only (uses Reuse PlatformRoleDependency (EPIC-SEC-01))
        # TODO: step 2: Count tenants by status (rule of EPIC-PLT-01) (uses TenantDirectoryPort.count_by_status)
        # TODO: step 3: This IST month: totals per tenant from the monthly rows (uses UsageMonthlyRepository.read_range)
        # TODO: step 4: Busiest tenants (3 now, 5 suggested) with share of all checks (uses PlatformOverviewService._busiest)
        # TODO: step 5: Tenants at 80% or more of the allowance, highest first; tenants with no allowance left out (uses PlatformOverviewService._near_allowance, AllowanceRulePort.is_near_allowance)
        # TODO: step 6: Read complete_up_to as data_to (uses UsageRollupStateRepository.read)
        # TODO: step 7: Shape the reply: names, codes, counts only (uses UsagePresenter.present_overview)
        raise NotImplementedError

