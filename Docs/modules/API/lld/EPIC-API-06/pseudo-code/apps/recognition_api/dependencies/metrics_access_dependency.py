"""
@file     apps/recognition_api/dependencies/metrics_access_dependency.py
@module   Input handling
@description
  Metrics route in Prometheus format.
  In plain words: Metrics route in Prometheus format. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/apps/recognition_api/dependencies/metrics_access_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-003
@subtask  ST-API06-003-BE-04
@contract C-API06-03
"""

class MetricsAccessDependency:
    """
    @class MetricsAccessDependency
    @story US-API06-003
    @subtask ST-API06-003-BE-04
    @contract C-API06-03
    In plain words: Metrics route in Prometheus format.
    @dependencies MetricsAccessPolicy.allows
    Class RTM: US-API06-003 | ST-API06-003-BE-04 | C-API06-03
    """

    def __call__(self):
        """
        @method MetricsAccessDependency.__call__
        @story US-API06-003
        """
        # TODO: step 1: Call the policy; the route `/metrics` answers only on its own path. (uses `MetricsAccessPolicy.allows`)
        # TODO: step 2: Production profile: no `/metrics` on any other path (AC-SEC-API-06-05). (uses `MetricsAccessPolicy.allows`)
        raise NotImplementedError

