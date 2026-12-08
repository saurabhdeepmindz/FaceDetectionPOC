"""
@file     libs/tenants/services/feature_check_service.py
@module   Session and credentials
@description
  A capability switched off for a tenant is refused on every route.
  In plain words: A capability switched off for a tenant is refused on every route. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/libs/tenants/services/feature_check_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-007
@subtask  ST-PLT02-007-BE-01
"""

class FeatureCheckService:
    """
    @class FeatureCheckService
    @story US-PLT02-007
    @subtask ST-PLT02-007-BE-01
    @owasp A01 AC-SEC-PLT-06-05
    In plain words: A capability switched off for a tenant is refused on every route.
    @dependencies none
    Class RTM: US-PLT02-007 | ST-PLT02-007-BE-01 | no contract | A01 AC-SEC-PLT-06-05
    """

    def is_enabled(self):
        """
        @method FeatureCheckService.is_enabled
        @story US-PLT02-007
        """
        # TODO: A capability switched off is refused on the server whatever the body or route says; a tenant cannot switch a capability on for itself
        raise NotImplementedError

    def require_enabled(self):
        """
        @method FeatureCheckService.require_enabled
        @story US-PLT02-007
        """
        # TODO: step 1: The pipeline asks with the tenant, the used count of this month and the capability it is about to run. (uses libs/pipeline (EPIC-API-02, EPIC-API-03))
        # TODO: step 2: Allowance: compare used with monthly_allowance; at or above gives the refusal when allowance_enforcement is stop, only a flag when it is warn. (uses AllowanceService.is_exhausted, LimitsSettings.allowance_enforcement)
        # TODO: step 3: Switch: read the tenant's row for the capability; no row means the default (off, Suggested); off raises FeatureNotEnabledException (control step for AC-SEC-PLT-06-05). (uses FeatureCheckService.require_enabled, TenantFeaturesRepository.list_for_tenant)
        # TODO: step 4: A capability flag in the request body is never read; only the server row decides. (uses FeatureCheckService.is_enabled)
        raise NotImplementedError

