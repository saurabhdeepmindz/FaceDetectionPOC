"""
@file     libs/observability/policies/metrics_access_policy.py
@module   Input handling
@description
  Metrics route in Prometheus format.
  In plain words: Metrics route in Prometheus format. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/observability/policies/metrics_access_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-003
@subtask  ST-API06-003-BE-03
@contract C-API06-03
"""

class MetricsAccessPolicy:
    """
    @class MetricsAccessPolicy
    @story US-API06-003
    @subtask ST-API06-003-BE-03
    @contract C-API06-03
    @owasp A01 AC-SEC-API-06-02
    In plain words: Metrics route in Prometheus format.
    @dependencies AuditService.record
    Class RTM: US-API06-003 | ST-API06-003-BE-03 | C-API06-03 | A01 AC-SEC-API-06-02
    """

    def allows(self):
        """
        @method MetricsAccessPolicy.allows
        @story US-API06-003
        """
        # TODO: step 1: Control (A01, A05, AC-SEC-API-06-02): allow when the source address is inside `metrics_allowed_networks`, or the request carries the monitoring credential (a bearer value compared in constant time with the value from the environment). Otherwise 403 `FORBIDDEN` (or 401 with no credential) and a security-log entry. (uses `AuditService.record`)
        raise NotImplementedError

