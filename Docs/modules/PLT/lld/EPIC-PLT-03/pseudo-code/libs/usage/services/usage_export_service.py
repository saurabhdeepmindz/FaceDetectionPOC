"""
@file     libs/usage/services/usage_export_service.py
@module   Audit and logging
@description
  Platform administrator: usage figures downloaded as a CSV file.
  In plain words: Platform administrator: usage figures downloaded as a CSV file. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@lld-file docs/modules/PLT/lld/EPIC-PLT-03/LLD-EPIC-PLT-03-platform-overview-and-usage-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-03/pseudo-code/libs/usage/services/usage_export_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT03-004
@subtask  ST-PLT03-004-BE-02
@contract C-PLT03-02
"""

class UsageExportService:
    """
    @class UsageExportService
    @story US-PLT03-004
    @subtask ST-PLT03-004-BE-02
    @contract C-PLT03-02
    @owasp A02 AC-SEC-PLT-07-04
    @owasp A09 AC-SEC-PLT-07-06
    In plain words: Platform administrator: usage figures downloaded as a CSV file.
    @dependencies none
    Class RTM: US-PLT03-004 | ST-PLT03-004-BE-02 | C-PLT03-02 | A02 AC-SEC-PLT-07-04; A09 AC-SEC-PLT-07-06
    """

    def export(self):
        """
        @method UsageExportService.export
        @story US-PLT03-004
        """
        # TODO: step 1: Same guard, schema and period checks as the report (format must be csv) (uses usage_router.get_usage)
        # TODO: step 2: Build the same rows (uses UsageReportService.build_report)
        # TODO: step 3: Write BOM, header, one row per tenant, total row; make unsafe cells text (uses UsageExportService.build_csv, CsvSafeTextService.safe_cell)
        # TODO: step 4: Write the audit entry (who, when, period, tenant filter) in the same unit of work; refuse the export if this fails (uses AuditService (EPIC-SEC-01))
        # TODO: step 5: Return file `platform-usage-<period>.csv` with Cache-Control no-store; the rate limit answers 429 (uses UsagePresenter.csv_headers)
        raise NotImplementedError

    def build_csv(self):
        """
        @method UsageExportService.build_csv
        @story US-PLT03-004
        """
        # TODO: CSV holds counts and tenant names and codes only; file name without personal data; no-store header
        raise NotImplementedError

