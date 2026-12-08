"""
@file     libs/telemetry/services/kpi_view_service.py
@module   Access control
@description
  strip(panel, data) (counts, rates, times only) [security].
  In plain words: strip(panel, data) (counts, rates, times only) [security]. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@lld-file docs/modules/TEN/lld/EPIC-TEN-10/LLD-EPIC-TEN-10-accuracy-and-speed-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-10/pseudo-code/libs/telemetry/services/kpi_view_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN10-001
@subtask  ST-TEN10-001-BE-07
@contract C-TEN10-01
"""

class KpiViewService:
    """
    @class KpiViewService
    @story US-TEN10-001
    @subtask ST-TEN10-001-BE-07
    @contract C-TEN10-01
    @owasp A02 AC-SEC-TEN-17-10
    In plain words: strip(panel, data) (counts, rates, times only) [security].
    @dependencies none
    Class RTM: US-TEN10-001 | ST-TEN10-001-BE-07 | C-TEN10-01 | A02 AC-SEC-TEN-17-10
    """

    def allowed_fields(self):
        """
        @method KpiViewService.allowed_fields
        @story US-TEN10-001
        """
        # TODO: Replies and files hold counts, rates and times only: no photo, template, employee id or test picture id
        raise NotImplementedError

