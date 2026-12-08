"""
@file     apps/admin_api/routers/monitoring/reports_router.py
@module   Configuration and delivery
@description
  Request a report.
  In plain words: Request a report. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/apps/admin_api/routers/monitoring/reports_router.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-006
@subtask  ST-API06-006-BE-15
@contract C-API06-06, C-API06-07, C-API06-08
"""

class ReportsRouter:
    """
    @class ReportsRouter
    @story US-API06-006
    @subtask ST-API06-006-BE-15
    @contract C-API06-06, C-API06-07, C-API06-08
    In plain words: Request a report.
    @dependencies ReportPresenter.present_job, ReportRequestSchema.check_lists, ReportRequestService.request, RolePermissionPolicy.allows
    Class RTM: US-API06-006 | ST-API06-006-BE-15 | C-API06-06, C-API06-07, C-API06-08
    """

    def request_report(self):
        """
        @method ReportsRouter.request_report
        @story US-API06-006
        """
        # TODO: step 1: Guard: console session of a Tenant Admin (platform session and role guards of `admin_api`). (uses `RolePermissionPolicy.allows`, `ReportRequestSchema.check_lists`, `ReportRequestService.request`, `ReportPresenter.present_job`)
        # TODO: step 2: Control (A01, AC-SEC-API-06-08, -09): `RolePermissionPolicy.allows(role, reports.manage)`; a device-scope key, a Platform user, a Viewer (20002, Appendix B 10) or any other caller gets 403 `FORBIDDEN` and a security-log entry. (uses `RolePermissionPolicy.allows`, `ReportRequestSchema.check_lists`, `ReportRequestService.request`, `ReportPresenter.present_job`)
        # TODO: step 3: Validate with `ReportRequestSchema`; call `ReportRequestService.request` once; return `ReportPresenter.present_job`. (uses `RolePermissionPolicy.allows`, `ReportRequestSchema.check_lists`, `ReportRequestService.request`, `ReportPresenter.present_job`)
        raise NotImplementedError

    def get_report(self):
        """
        @method ReportsRouter.get_report
        @story US-API06-006
        """
        # TODO: steps of ReportsRouter.get_report as the LLD slice describes them
        raise NotImplementedError

    def download_report(self):
        """
        @method ReportsRouter.download_report
        @story US-API06-006
        """
        # TODO: steps of ReportsRouter.download_report as the LLD slice describes them
        raise NotImplementedError

