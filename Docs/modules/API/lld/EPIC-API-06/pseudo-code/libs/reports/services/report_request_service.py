"""
@file     libs/reports/services/report_request_service.py
@module   Configuration and delivery
@description
  Request a report.
  In plain words: Request a report. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/reports/services/report_request_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-006
@subtask  ST-API06-006-BE-10
@contract C-API06-06
"""

class ReportRequestService:
    """
    @class ReportRequestService
    @story US-API06-006
    @subtask ST-API06-006-BE-10
    @contract C-API06-06
    @owasp A04 AC-SEC-API-06-13
    In plain words: Request a report.
    @dependencies AuditService.record, JobQueuePort.enqueue, ReportJobRepository.add, ReportJobRepository.find_by_idempotency, ReportPeriodPolicy.clamp
    Class RTM: US-API06-006 | ST-API06-006-BE-10 | C-API06-06 | A04 AC-SEC-API-06-13
    """

    def request(self):
        """
        @method ReportRequestService.request
        @story US-API06-006
        """
        # TODO: step 1: Take the tenant from the session only. (uses `ReportPeriodPolicy.clamp`, `ReportJobRepository.find_by_idempotency`, `ReportJobRepository.add`, `AuditService.record`, `JobQueuePort.enqueue`)
        # TODO: step 2: `ReportPeriodPolicy.clamp`: limit the period (suggested maximum 31 days and a row cap); `retention_note` marks a period older than the log retention as partial (AC-API-06-13). (uses `ReportPeriodPolicy.clamp`, `ReportJobRepository.find_by_idempotency`, `ReportJobRepository.add`, `AuditService.record`, `JobQueuePort.enqueue`)
        # TODO: step 3: Control (A04, AC-SEC-API-06-13): `_find_repeat` looks for a job with the same `Idempotency-Key` (or same tenant, type, period, format within one minute); a repeat returns the first job id and creates nothing. (uses `ReportPeriodPolicy.clamp`, `ReportJobRepository.find_by_idempotency`, `ReportJobRepository.add`, `AuditService.record`, `JobQueuePort.enqueue`)
        # TODO: step 4: Control (A09, AC-SEC-API-06-18): in one transaction add the job row (`queued`) and `AuditService.record` (who, what, when; no report content). (uses `ReportPeriodPolicy.clamp`, `ReportJobRepository.find_by_idempotency`, `ReportJobRepository.add`, `AuditService.record`, `JobQueuePort.enqueue`)
        # TODO: step 5: After commit queue the job message `report_export` and return the id. (uses `ReportPeriodPolicy.clamp`, `ReportJobRepository.find_by_idempotency`, `ReportJobRepository.add`, `AuditService.record`, `JobQueuePort.enqueue`)
        raise NotImplementedError

    def _find_repeat(self):
        """
        @method ReportRequestService._find_repeat
        @story US-API06-006
        """
        # TODO: The same report request sent twice creates one job
        raise NotImplementedError

