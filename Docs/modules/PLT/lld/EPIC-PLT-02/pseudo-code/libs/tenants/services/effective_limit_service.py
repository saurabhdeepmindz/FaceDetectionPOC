"""
@file     libs/tenants/services/effective_limit_service.py
@module   Session and credentials
@description
  Calls over the tenant's limit are refused with 429 and the quota headers.
  In plain words: Calls over the tenant's limit are refused with 429 and the quota headers. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/libs/tenants/services/effective_limit_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-005
@subtask  ST-PLT02-005-BE-01
"""

class EffectiveLimitService:
    """
    @class EffectiveLimitService
    @story US-PLT02-005
    @subtask ST-PLT02-005-BE-01
    In plain words: Calls over the tenant's limit are refused with 429 and the quota headers.
    @dependencies none
    Class RTM: US-PLT02-005 | ST-PLT02-005-BE-01 | no contract
    """

    def rate_limit_for(self):
        """
        @method EffectiveLimitService.rate_limit_for
        @story US-PLT02-005
        """
        # TODO: step 1: The tenant comes from the verified key, never from the body. (uses TenantScopeService.resolve_tenant (EPIC-SEC-01))
        # TODO: step 2: Read the tenant's requests_per_minute (default 600 when absent, Annex D.1). (uses TenantLimitsRepository.get, LimitsSettings.default_rate_limit_rpm)
        # TODO: step 3: If the key carries its own lower value, use the lower; the tenant value is the ceiling (assumed, TBD-PLT02-08). (uses EffectiveLimitService.rate_limit_for)
        # TODO: step 4: Any error in the lookup raises LimitCheckFailedException; the dependency refuses with the standard error (control step for AC-SEC-PLT-06-09). (uses limits_reader_dependency.read_effective_limit)
        # TODO: step 5: RateLimitService counts the call for this key and this minute; over the limit gives 429 with the code from LimitReplyCode (control step for AC-SEC-PLT-06-04). (uses RateLimitService.check, rate_limit_dependency.set_limit_headers)
        raise NotImplementedError

    def allowance_for(self):
        """
        @method EffectiveLimitService.allowance_for
        @story US-PLT02-005
        """
        # TODO: steps of EffectiveLimitService.allowance_for as the LLD slice describes them
        raise NotImplementedError

