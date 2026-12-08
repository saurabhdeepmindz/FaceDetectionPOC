"""
@file     libs/reports/services/report_schedule_service.py
@module   Front-end shared pieces
@description
  Schedule a report for named users.
  In plain words: Schedule a report for named users. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/reports/services/report_schedule_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-009
@subtask  ST-API06-009-BE-06
@contract C-API06-09, C-API06-10
"""

class ReportScheduleService:
    """
    @class ReportScheduleService
    @story US-API06-009
    @subtask ST-API06-009-BE-06
    @contract C-API06-09, C-API06-10
    @owasp A01 AC-SEC-API-06-16
    In plain words: Schedule a report for named users.
    @dependencies AuditService.record, ReportScheduleRepository.add, ReportScheduleRepository.delete, TenantUsersPort.emails_of
    Class RTM: US-API06-009 | ST-API06-009-BE-06 | C-API06-09, C-API06-10 | A01 AC-SEC-API-06-16
    """

    def create(self):
        """
        @method ReportScheduleService.create
        @story US-API06-009
        """
        # TODO: step 1: Same role guard as slice E1 (`RolePermissionPolicy.allows`, `reports.manage`). (uses `TenantUsersPort.emails_of`, `ReportScheduleRepository.add`, `AuditService.record`)
        # TODO: step 2: `validate_recipients`: Control (A02, A01, AC-SEC-API-06-16): every recipient must be a user of the caller's tenant (`TenantUsersPort.emails_of`) and, to match the download rule, a Tenant Admin (Appendix B 10); an outside address is refused with 400 naming the field. (uses `TenantUsersPort.emails_of`, `ReportScheduleRepository.add`, `AuditService.record`)
        # TODO: step 3: In one transaction save the schedule and recipients and `AuditService.record`. Cadence is daily, weekly or monthly at 07:00 IST (suggested; Appendix B 4 gives none). (uses `TenantUsersPort.emails_of`, `ReportScheduleRepository.add`, `AuditService.record`)
        raise NotImplementedError

    def delete(self):
        """
        @method ReportScheduleService.delete
        @story US-API06-009
        """
        # TODO: step 1: Load with the tenant filter (`NOT_FOUND` for another tenant's schedule); delete or set inactive; write the audit entry. Further sends stop at once (AC-API-06-15). (uses `ReportScheduleRepository.delete`, `AuditService.record`)
        raise NotImplementedError

    def validate_recipients(self):
        """
        @method ReportScheduleService.validate_recipients
        @story US-API06-009
        """
        # TODO: A schedule may name only users of the same tenant; an outside address is refused
        raise NotImplementedError

