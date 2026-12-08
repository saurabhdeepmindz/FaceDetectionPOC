"""
@file     libs/telemetry/policies/telemetry_period_policy.py
@module   Platform security
@description
  Tenant user: figures of the dashboard tiles for a period and gate.
  In plain words: Tenant user: figures of the dashboard tiles for a period and gate. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@lld-file docs/modules/TEN/lld/EPIC-TEN-01/LLD-EPIC-TEN-01-tenant-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-01/pseudo-code/libs/telemetry/policies/telemetry_period_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN01-003
@subtask  ST-TEN01-003-BE-02
@contract C-TEN01-03
"""

class TelemetryPeriodPolicy:
    """
    @class TelemetryPeriodPolicy
    @story US-TEN01-003
    @subtask ST-TEN01-003-BE-02
    @contract C-TEN01-03
    @owasp A04 AC-SEC-TEN-03-07
    In plain words: Tenant user: figures of the dashboard tiles for a period and gate.
    @dependencies none
    Class RTM: US-TEN01-003 | ST-TEN01-003-BE-02 | C-TEN01-03 | A04 AC-SEC-TEN-03-07
    """

    def check(self):
        """
        @method TelemetryPeriodPolicy.check
        @story US-TEN01-003
        """
        # TODO: Repeated export or series requests and ranges beyond the limit are limited or refused; other tenants stay served
        raise NotImplementedError

