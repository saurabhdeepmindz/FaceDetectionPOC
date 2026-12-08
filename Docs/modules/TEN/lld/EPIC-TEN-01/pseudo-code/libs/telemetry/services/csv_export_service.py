"""
@file     libs/telemetry/services/csv_export_service.py
@module   Audit and logging
@description
  Tenant user: the table of a panel as a CSV file.
  In plain words: Tenant user: the table of a panel as a CSV file. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@lld-file docs/modules/TEN/lld/EPIC-TEN-01/LLD-EPIC-TEN-01-tenant-dashboard-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-01/pseudo-code/libs/telemetry/services/csv_export_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN01-005
@subtask  ST-TEN01-005-BE-01
@contract C-TEN01-05
"""

class CsvExportService:
    """
    @class CsvExportService
    @story US-TEN01-005
    @subtask ST-TEN01-005-BE-01
    @contract C-TEN01-05
    @owasp A03 AC-SEC-TEN-03-05
    @owasp A09 AC-SEC-TEN-03-08
    In plain words: Tenant user: the table of a panel as a CSV file.
    @dependencies none
    Class RTM: US-TEN01-005 | ST-TEN01-005-BE-01 | C-TEN01-05 | A03 AC-SEC-TEN-03-05; A09 AC-SEC-TEN-03-08
    """

    def export_csv(self):
        """
        @method CsvExportService.export_csv
        @story US-TEN01-005
        """
        # TODO: step 1: Same session, role and parameter checks as the series call; format must be csv (uses kpis_router.get_kpi_series)
        # TODO: step 2: Read the series of the panel (uses SeriesService.series)
        # TODO: step 3: Write the header and the rows; a cell starting with = + - or @ is made text (uses Reuse CsvSafeTextService.safe_cell (EPIC-PLT-03))
        # TODO: step 4: Write the audit entry (who, panel, period, gate, time) in the same unit of work; refuse the export if this fails (uses Reuse AuditService (EPIC-SEC-01))
        # TODO: step 5: Return the file named from panel, period and gate, with Cache-Control no-store; rate limit answers 429 (uses KpisPresenter.csv_headers)
        raise NotImplementedError

