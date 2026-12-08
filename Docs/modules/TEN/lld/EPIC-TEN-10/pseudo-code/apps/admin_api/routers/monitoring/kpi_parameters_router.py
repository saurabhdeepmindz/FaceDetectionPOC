"""
@file     apps/admin_api/routers/monitoring/kpi_parameters_router.py
@module   Access control
@description
  Parameter table with the status set on the server.
  In plain words: Parameter table with the status set on the server. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/apps/admin_api/routers/monitoring/kpi_parameters_router.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-001
@subtask  ST-TEN10-001-BE-01
@contract C-TEN10-01
"""

class kpi_parameters_router:
    """
    @class kpi_parameters_router
    @story US-TEN10-001
    @subtask ST-TEN10-001-BE-01
    @contract C-TEN10-01
    @owasp A05 AC-SEC-TEN-17-15
    In plain words: Parameter table with the status set on the server.
    @dependencies KpiPresenter.present_parameters, KpiViewService.strip, ParametersQuerySchema.check_period, ParametersService.get_parameters, RateLimitService.hit, RolePermissionPolicy.allows, SessionAuthenticationService.authenticate, TelemetryQueryPolicy.check_gate, TenantScopeService.tenant_for, kpi_write_refusal_router.refuse_write, require_kpi_reader
    Class RTM: US-TEN10-001 | ST-TEN10-001-BE-01 | C-TEN10-01 | A05 AC-SEC-TEN-17-15
    """

    def get_parameters(self):
        """
        @method kpi_parameters_router.get_parameters
        @story US-TEN10-001
        """
        # TODO: step 1: Guards: session, role (Administrator or Viewer of a tenant), tenant from the session; platform users refused and audited; rate limit. (uses `require_kpi_reader`, `SessionAuthenticationService.authenticate`, `RolePermissionPolicy.allows`, `TenantScopeService.tenant_for`, `RateLimitService.hit`)
        # TODO: step 2: Check period, gate (must belong to the tenant) and format (JSON or CSV); anything else is refused naming the field. (uses `ParametersQuerySchema.check_period`, `TelemetryQueryPolicy.check_gate`)
        # TODO: step 3: One service call. (uses `ParametersService.get_parameters`)
        # TODO: step 4: Present: counts, rates and times only; the standard shape. (uses `KpiPresenter.present_parameters`, `KpiViewService.strip`)
        # TODO: step 5: POST, PUT, PATCH and DELETE on any `/kpis` path run the guard and answer FORBIDDEN or 405; no route stores or changes a run or a target. (uses `kpi_write_refusal_router.refuse_write`)
        raise NotImplementedError

