"""
@file     apps/recognition_api/dependencies/telemetry_dependency.py
@module   Input handling
@description
  Integrator developer reads the summary figures of the tenant.
  In plain words: Integrator developer reads the summary figures of the tenant. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@lld-file docs/modules/TEN/lld/EPIC-TEN-01/LLD-EPIC-TEN-01-tenant-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-01/pseudo-code/apps/recognition_api/dependencies/telemetry_dependency.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN01-001
@subtask  ST-TEN01-001-BE-09
@contract C-TEN01-01, C-TEN01-02
"""

class telemetry_dependency:
    """
    @class telemetry_dependency
    @story US-TEN01-001
    @subtask ST-TEN01-001-BE-09
    @contract C-TEN01-01, C-TEN01-02
    In plain words: Integrator developer reads the summary figures of the tenant.
    @dependencies none
    Class RTM: US-TEN01-001 | ST-TEN01-001-BE-09 | C-TEN01-01, C-TEN01-02
    """

    def get_summary_service(self):
        """
        @method telemetry_dependency.get_summary_service
        @story US-TEN01-001
        """
        # TODO: steps of telemetry_dependency.get_summary_service as the LLD slice describes them
        raise NotImplementedError

    def get_series_service(self):
        """
        @method telemetry_dependency.get_series_service
        @story US-TEN01-001
        """
        # TODO: steps of telemetry_dependency.get_series_service as the LLD slice describes them
        raise NotImplementedError

