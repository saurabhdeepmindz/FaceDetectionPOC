"""
@file     libs/reports/services/report_builder_service.py
@module   Error handling
@description
  Report job, status and failure.
  In plain words: Report job, status and failure. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/reports/services/report_builder_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-007
@subtask  ST-API06-007-BE-07
@contract C-API06-07
"""

class ReportBuilderService:
    """
    @class ReportBuilderService
    @story US-API06-007
    @subtask ST-API06-007-BE-07
    @contract C-API06-07
    In plain words: Report job, status and failure.
    @dependencies ReportDataPort.checks, ReportDataPort.refusals_by_reason, ReportDataPort.usage
    Class RTM: US-API06-007 | ST-API06-007-BE-07 | C-API06-07
    """

    def build(self):
        """
        @method ReportBuilderService.build
        @story US-API06-007
        """
        # TODO: step 1: `_rows_for`: ask `ReportDataPort` for `checks`, `refusals_by_reason` or `usage` for the tenant and period (stand-in `EmptyReportDataService` until EPIC-TEN-07 and EPIC-TEN-08 exist). (uses `ReportDataPort.checks`, `ReportDataPort.refusals_by_reason`, `ReportDataPort.usage`)
        # TODO: step 2: Leave out test-key rows from usage and checks of the usage type (FR-033.2). (uses `ReportDataPort.checks`, `ReportDataPort.refusals_by_reason`, `ReportDataPort.usage`)
        # TODO: step 3: Add a line that says when the period is only partly covered by the retained data (AC-API-06-13). No image or template field exists in any row. (uses `ReportDataPort.checks`, `ReportDataPort.refusals_by_reason`, `ReportDataPort.usage`)
        raise NotImplementedError

    def _rows_for(self):
        """
        @method ReportBuilderService._rows_for
        @story US-API06-007
        """
        # TODO: steps of ReportBuilderService._rows_for as the LLD slice describes them
        raise NotImplementedError

