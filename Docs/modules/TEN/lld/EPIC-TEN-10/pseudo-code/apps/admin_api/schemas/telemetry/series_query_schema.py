"""
@file     apps/admin_api/schemas/telemetry/series_query_schema.py
@module   Input handling
@description
  check_max_points [security].
  In plain words: check_max_points [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/apps/admin_api/schemas/telemetry/series_query_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-002
@subtask  ST-TEN10-002-BE-07
@contract C-TEN10-03
"""

class SeriesQuerySchema:
    """
    @class SeriesQuerySchema
    @story US-TEN10-002
    @subtask ST-TEN10-002-BE-07
    @contract C-TEN10-03
    @owasp A04 AC-SEC-TEN-17-09
    In plain words: check_max_points [security].
    @dependencies none
    Class RTM: US-TEN10-002 | ST-TEN10-002-BE-07 | C-TEN10-03 | A04 AC-SEC-TEN-17-09
    """

    def check_metric(self):
        """
        @method SeriesQuerySchema.check_metric
        @story US-TEN10-002
        """
        # TODO: A series request for more points than the maximum is refused
        raise NotImplementedError

