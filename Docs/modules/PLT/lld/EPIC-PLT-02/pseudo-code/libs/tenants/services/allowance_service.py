"""
@file     libs/tenants/services/allowance_service.py
@module   Session and credentials
@description
  A tenant that has used its whole monthly allowance is refused.
  In plain words: A tenant that has used its whole monthly allowance is refused. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/libs/tenants/services/allowance_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-006
@subtask  ST-PLT02-006-BE-01
"""

class AllowanceService:
    """
    @class AllowanceService
    @story US-PLT02-006
    @subtask ST-PLT02-006-BE-01
    In plain words: A tenant that has used its whole monthly allowance is refused.
    @dependencies none
    Class RTM: US-PLT02-006 | ST-PLT02-006-BE-01 | no contract
    """

    def is_exhausted(self):
        """
        @method AllowanceService.is_exhausted
        @story US-PLT02-006
        """
        # TODO: steps of AllowanceService.is_exhausted as the LLD slice describes them
        raise NotImplementedError

    def decide(self):
        """
        @method AllowanceService.decide
        @story US-PLT02-006
        """
        # TODO: step 1: The pipeline asks with the tenant, the used count of this month and the capability it is about to run. (uses libs/pipeline (EPIC-API-02, EPIC-API-03))
        # TODO: step 2: Allowance: compare used with monthly_allowance; at or above gives the refusal when allowance_enforcement is stop, only a flag when it is warn. (uses AllowanceService.is_exhausted, LimitsSettings.allowance_enforcement)
        # TODO: step 3: Switch: read the tenant's row for the capability; no row means the default (off, Suggested); off raises FeatureNotEnabledException (control step for AC-SEC-PLT-06-05). (uses FeatureCheckService.require_enabled, TenantFeaturesRepository.list_for_tenant)
        # TODO: step 4: A capability flag in the request body is never read; only the server row decides. (uses FeatureCheckService.is_enabled)
        raise NotImplementedError

