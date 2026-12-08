"""
@file     libs/telemetry/policies/metric_catalog_policy.py
@module   Platform security
@description
  Integrator developer reads one series for a graph.
  In plain words: Integrator developer reads one series for a graph. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@lld-file docs/modules/TEN/lld/EPIC-TEN-01/LLD-EPIC-TEN-01-tenant-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-01/pseudo-code/libs/telemetry/policies/metric_catalog_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN01-002
@subtask  ST-TEN01-002-BE-02
@contract C-TEN01-02, C-TEN01-04
"""

class MetricCatalogPolicy:
    """
    @class MetricCatalogPolicy
    @story US-TEN01-002
    @subtask ST-TEN01-002-BE-02
    @contract C-TEN01-02, C-TEN01-04
    @owasp A03 AC-SEC-TEN-03-04
    In plain words: Integrator developer reads one series for a graph.
    @dependencies none
    Class RTM: US-TEN01-002 | ST-TEN01-002-BE-02 | C-TEN01-02, C-TEN01-04 | A03 AC-SEC-TEN-03-04
    """

    def require_allowed(self):
        """
        @method MetricCatalogPolicy.require_allowed
        @story US-TEN01-002
        """
        # TODO: A metric name not on the allowed list of eight is refused; names map to fixed queries
        raise NotImplementedError

