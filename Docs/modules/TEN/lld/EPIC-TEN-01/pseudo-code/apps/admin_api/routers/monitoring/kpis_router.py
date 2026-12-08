"""
@file     apps/admin_api/routers/monitoring/kpis_router.py
@module   Session and credentials
@description
  Tenant user: figures of the dashboard tiles for a period and gate.
  In plain words: Tenant user: figures of the dashboard tiles for a period and gate. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@lld-file docs/modules/TEN/lld/EPIC-TEN-01/LLD-EPIC-TEN-01-tenant-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-01/pseudo-code/apps/admin_api/routers/monitoring/kpis_router.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN01-003
@subtask  ST-TEN01-003-BE-13
@contract C-TEN01-03
"""

class kpis_router:
    """
    @class kpis_router
    @story US-TEN01-003
    @subtask ST-TEN01-003-BE-13
    @contract C-TEN01-03
    @owasp A01 AC-SEC-TEN-03-02
    @owasp A01 AC-SEC-TEN-03-09
    In plain words: Tenant user: figures of the dashboard tiles for a period and gate.
    @dependencies none
    Class RTM: US-TEN01-003 | ST-TEN01-003-BE-13 | C-TEN01-03 | A01 AC-SEC-TEN-03-02; A01 AC-SEC-TEN-03-09
    """

    def get_kpis(self):
        """
        @method kpis_router.get_kpis
        @story US-TEN01-003
        """
        # TODO: step 1: Guard: session and role (Tenant Admin or Viewer); platform roles, ended or idle sessions refused (401 or 403, logged) (uses Reuse session and role guard (EPIC-SEC-01))
        # TODO: step 2: Validate from, to, gate; dates are IST days (uses KpisQuerySchema.validate_filters, TelemetryPeriodPolicy.check)
        # TODO: step 3: Gate must be a group of the tenant (uses GateScopeService.require_gate)
        # TODO: step 4: Sum the roll-ups: checks, spoofs blocked, refused with share, p95 against the target (uses SummaryService.summary)
        # TODO: step 5: Add tenant status, gate list, has_data and data_to (uses DashboardStateService.state_of)
        # TODO: step 6: Shape: counts, shares, times only (uses KpisPresenter.present_kpis)
        raise NotImplementedError

    def get_kpi_series(self):
        """
        @method kpis_router.get_kpi_series
        @story US-TEN01-003
        """
        # TODO: No valid sign-in or expired: refused with the standard error, no figure, security log entry
        raise NotImplementedError

class kpis_router:
    """
    @class kpis_router
    @story US-TEN01-004
    @subtask ST-TEN01-004-BE-03
    @contract C-TEN01-04
    @owasp A01 AC-SEC-TEN-03-02
    @owasp A01 AC-SEC-TEN-03-09
    In plain words: Tenant user: series of each panel for a period and gate.
    @dependencies none
    Class RTM: US-TEN01-004 | ST-TEN01-004-BE-03 | C-TEN01-04 | A01 AC-SEC-TEN-03-02; A01 AC-SEC-TEN-03-09
    """

    def get_kpi_series(self):
        """
        @method kpis_router.get_kpi_series
        @story US-TEN01-004
        """
        # TODO: No valid sign-in or expired: refused with the standard error, no figure, security log entry
        raise NotImplementedError

class kpis_router:
    """
    @class kpis_router
    @story US-TEN01-005
    @subtask ST-TEN01-005-BE-02
    @contract C-TEN01-05
    @owasp A01 AC-SEC-TEN-03-02
    @owasp A01 AC-SEC-TEN-03-09
    In plain words: Tenant user: the table of a panel as a CSV file.
    @dependencies none
    Class RTM: US-TEN01-005 | ST-TEN01-005-BE-02 | C-TEN01-05 | A01 AC-SEC-TEN-03-02; A01 AC-SEC-TEN-03-09
    """

    def get_kpi_series(self):
        """
        @method kpis_router.get_kpi_series
        @story US-TEN01-005
        """
        # TODO: No valid sign-in or expired: refused with the standard error, no figure, security log entry
        raise NotImplementedError

