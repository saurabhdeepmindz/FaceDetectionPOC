"""
@file     apps/scheduler/tasks/scheduled_report_task.py
@module   Front-end shared pieces
@description
  Schedule a report for named users.
  In plain words: Schedule a report for named users. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/apps/scheduler/tasks/scheduled_report_task.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-009
@subtask  ST-API06-009-BE-10
@contract C-API06-09
"""

class ScheduledReportTask:
    """
    @class ScheduledReportTask
    @story US-API06-009
    @subtask ST-API06-009-BE-10
    @contract C-API06-09
    In plain words: Schedule a report for named users.
    @dependencies ReportMailService.send_link, ReportRequestService.request, ReportScheduleRepository.list_due
    Class RTM: US-API06-009 | ST-API06-009-BE-10 | C-API06-09
    """

    def run(self):
        """
        @method ScheduledReportTask.run
        @story US-API06-009
        """
        # TODO: step 1: Every 15 minutes list due schedules (`list_due`). (uses `ReportScheduleRepository.list_due`, `ReportRequestService.request`, `ReportMailService.send_link`)
        # TODO: step 2: For each, call `ReportRequestService.request` (the same path as a manual request, with a stored requester) and set `next_run_at`. (uses `ReportScheduleRepository.list_due`, `ReportRequestService.request`, `ReportMailService.send_link`)
        # TODO: step 3: When the job is `done`, `ReportMailService.send_link` for each recipient. (uses `ReportScheduleRepository.list_due`, `ReportRequestService.request`, `ReportMailService.send_link`)
        raise NotImplementedError

