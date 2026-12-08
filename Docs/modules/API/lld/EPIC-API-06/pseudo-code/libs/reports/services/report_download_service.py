"""
@file     libs/reports/services/report_download_service.py
@module   Security test set
@description
  Download a report file safely.
  In plain words: Download a report file safely. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/reports/services/report_download_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-008
@subtask  ST-API06-008-BE-04
@contract C-API06-08
"""

class ReportDownloadService:
    """
    @class ReportDownloadService
    @story US-API06-008
    @subtask ST-API06-008-BE-04
    @contract C-API06-08
    @owasp A02 AC-SEC-API-06-14
    In plain words: Download a report file safely.
    @dependencies AuditService.record, ReportJobRepository.get, ReportStoragePort.signed_url
    Class RTM: US-API06-008 | ST-API06-008-BE-04 | C-API06-08 | A02 AC-SEC-API-06-14
    """

    def link_for(self):
        """
        @method ReportDownloadService.link_for
        @story US-API06-008
        """
        # TODO: step 1: Load the job with the tenant filter; another tenant's job or a missing file gives `NOT_FOUND`; an expired job gives `NOT_FOUND` (AC-API-06-14). (uses `ReportJobRepository.get`, `ReportStoragePort.signed_url`, `AuditService.record`)
        # TODO: step 2: Control (A02, A01, AC-SEC-API-06-14): ask `ReportStoragePort.signed_url` for a link that lives 5 minutes and points into the tenant's own export folder. (uses `ReportJobRepository.get`, `ReportStoragePort.signed_url`, `AuditService.record`)
        # TODO: step 3: `ReportsRouter.download_report` answers a 307 redirect to that link with `Cache-Control: no-store` (the platform `SecurityHeadersMiddleware`), so browsers and proxies do not keep it. (uses `ReportJobRepository.get`, `ReportStoragePort.signed_url`, `AuditService.record`)
        # TODO: step 4: `AuditService.record` writes who downloaded which report (AC-SEC-API-06-18). (uses `ReportJobRepository.get`, `ReportStoragePort.signed_url`, `AuditService.record`)
        raise NotImplementedError

