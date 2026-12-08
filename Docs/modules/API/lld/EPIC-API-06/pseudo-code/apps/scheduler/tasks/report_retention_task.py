"""
@file     apps/scheduler/tasks/report_retention_task.py
@module   Security test set
@description
  Download a report file safely.
  In plain words: Download a report file safely. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/apps/scheduler/tasks/report_retention_task.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-008
@subtask  ST-API06-008-BE-05
@contract C-API06-08
"""

class ReportRetentionTask:
    """
    @class ReportRetentionTask
    @story US-API06-008
    @subtask ST-API06-008-BE-05
    @contract C-API06-08
    In plain words: Download a report file safely.
    @dependencies ReportJobRepository.mark, ReportStoragePort.delete_older_than
    Class RTM: US-API06-008 | ST-API06-008-BE-05 | C-API06-08
    """

    def run(self):
        """
        @method ReportRetentionTask.run
        @story US-API06-008
        """
        # TODO: step 1: Daily: mark `done` jobs older than 30 days `expired`; call `ReportStoragePort.delete_older_than` for the tenant folders; the download then answers `NOT_FOUND`. An object-storage lifecycle rule of 30 days is a second safety net (section 11 point 19). (uses `ReportStoragePort.delete_older_than`, `ReportJobRepository.mark`)
        raise NotImplementedError

