"""
@file     libs/telemetry/services/summary_service.py
@module   Input handling
@description
  Integrator developer reads the summary figures of the tenant.
  In plain words: Integrator developer reads the summary figures of the tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@lld-file docs/modules/TEN/lld/EPIC-TEN-01/LLD-EPIC-TEN-01-tenant-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-01/pseudo-code/libs/telemetry/services/summary_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN01-001
@subtask  ST-TEN01-001-BE-07
@contract C-TEN01-01, C-TEN01-03
"""

class SummaryService:
    """
    @class SummaryService
    @story US-TEN01-001
    @subtask ST-TEN01-001-BE-07
    @contract C-TEN01-01, C-TEN01-03
    In plain words: Integrator developer reads the summary figures of the tenant.
    @dependencies none
    Class RTM: US-TEN01-001 | ST-TEN01-001-BE-07 | C-TEN01-01, C-TEN01-03
    """

    def summary(self):
        """
        @method SummaryService.summary
        @story US-TEN01-001
        """
        # TODO: step 1: Guard: key and admin scope; tenant from the key (a revoked key is 401, a small scope is 403, audited) (uses Reuse api_key_dependency, tenant_dependency (EPIC-SEC-01))
        # TODO: step 2: Validate period or metric, dates, gate, step against the allowed values and the longest range (uses SummaryQuerySchema.validate_filters, SeriesQuerySchema.validate_filters, MetricCatalogPolicy.require_allowed)
        # TODO: step 3: Check the gate belongs to the tenant (else 404) (uses GateScopeService.require_gate)
        # TODO: step 4: Sum or build points from the roll-ups; outcome shares add up to 100% (uses DatabaseCheckRollupRepository.sum_range, SeriesPointBuilder.build_outcome)
        # TODO: step 5: Shape: counts, shares, times only (uses TelemetryPresenter.present_summary)
        # TODO: step 6: Rate limit and range limit answer 429 with Retry-After (uses Reuse RateLimitService (EPIC-SEC-01), TelemetryPeriodPolicy.check)
        raise NotImplementedError

