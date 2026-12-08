"""
@file     libs/reports/services/report_status_service.py
@module   Error handling
@description
  Report job, status and failure.
  In plain words: Report job, status and failure. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/reports/services/report_status_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-007
@subtask  ST-API06-007-BE-01
@contract C-API06-07
"""

class ReportStatusService:
    """
    @class ReportStatusService
    @story US-API06-007
    @subtask ST-API06-007-BE-01
    @contract C-API06-07
    @owasp A01 AC-SEC-API-06-10
    In plain words: Report job, status and failure.
    @dependencies ReportJobRepository.get, TenantScopeService.scope_for
    Class RTM: US-API06-007 | ST-API06-007-BE-01 | C-API06-07 | A01 AC-SEC-API-06-10
    """

    def get(self):
        """
        @method ReportStatusService.get
        @story US-API06-007
        """
        # TODO: step 1: Control (A01, AC-SEC-API-06-10): load the job with the tenant filter from the session (`TenantScopeService.scope_for`); a job of another tenant gives `NOT_FOUND` and nothing of it is shown. (uses `ReportJobRepository.get`, `TenantScopeService.scope_for`)
        # TODO: step 2: Return status and progress; for `failed` only a generic message, no internal detail. (uses `ReportJobRepository.get`, `TenantScopeService.scope_for`)
        raise NotImplementedError

