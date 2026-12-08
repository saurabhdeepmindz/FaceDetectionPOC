"""
@file     apps/recognition_api/dependencies/metrics_access_dependency.py
@module   Access control
@description
  MetricsAccessDependency require_internal. Thin: one call to InternalNetworkPolicy.is_internal; refusal is FORBIDDEN in the standard body.
  In plain words: MetricsAccessDependency require_internal. Thin: one call to InternalNetworkPolicy.is_internal; refusal is FORBIDDEN in the standard body. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@lld-file docs/modules/API/lld/EPIC-API-08/LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-08/pseudo-code/apps/recognition_api/dependencies/metrics_access_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-API08-001
@subtask  ST-API08-001-BE-06
@contract C-API08-03
"""

class MetricsAccessDependency:
    """
    @class MetricsAccessDependency
    @story US-API08-001
    @subtask ST-API08-001-BE-06
    @contract C-API08-03
    In plain words: MetricsAccessDependency require_internal. Thin: one call to InternalNetworkPolicy.is_internal; refusal is FORBIDDEN in the standard body.
    @dependencies none
    Class RTM: US-API08-001 | ST-API08-001-BE-06 | C-API08-03
    """

    def run(self):
        """
        @method MetricsAccessDependency.run
        @story US-API08-001
        """
        # TODO: steps of MetricsAccessDependency.run as the LLD slice describes them
        raise NotImplementedError

