"""
@file     apps/worker/tasks/export_report_task.py
@module   Error handling
@description
  Report job, status and failure.
  In plain words: Report job, status and failure. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/apps/worker/tasks/export_report_task.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-007
@subtask  ST-API06-007-BE-08
@contract C-API06-07
"""

class ExportReportTask:
    """
    @class ExportReportTask
    @story US-API06-007
    @subtask ST-API06-007-BE-08
    @contract C-API06-07
    In plain words: Report job, status and failure.
    @dependencies CsvWriterService.write, ReportBuilderService.build, ReportJobMessage.from_json, ReportStatusPolicy.can_move, ReportStoragePort.put
    Class RTM: US-API06-007 | ST-API06-007-BE-08 | C-API06-07
    """

    def run(self):
        """
        @method ExportReportTask.run
        @story US-API06-007
        """
        # TODO: step 1: Read and validate the message with `ReportJobMessage.from_json`. (uses `ReportJobMessage.from_json`, `ReportBuilderService.build`, `CsvWriterService.write`, `ReportStoragePort.put`, `ReportStatusPolicy.can_move`)
        # TODO: step 2: Mark `running` (`ReportStatusPolicy.can_move`). (uses `ReportJobMessage.from_json`, `ReportBuilderService.build`, `CsvWriterService.write`, `ReportStoragePort.put`, `ReportStatusPolicy.can_move`)
        # TODO: step 3: Build the rows with `ReportBuilderService.build` for that tenant only; write the file with `CsvWriterService.write` and `ReportStoragePort.put` under `tenant/<id>/exports/`. (uses `ReportJobMessage.from_json`, `ReportBuilderService.build`, `CsvWriterService.write`, `ReportStoragePort.put`, `ReportStatusPolicy.can_move`)
        # TODO: step 4: Mark `done` with `expires_at` 30 days ahead. (uses `ReportJobMessage.from_json`, `ReportBuilderService.build`, `CsvWriterService.write`, `ReportStoragePort.put`, `ReportStatusPolicy.can_move`)
        # TODO: step 5: `_fail`: on an error retry up to twice (queue retry); then mark `failed` with a code and tell the requester that the report failed, with no internal detail (AC-API-06-12). (uses `ReportJobMessage.from_json`, `ReportBuilderService.build`, `CsvWriterService.write`, `ReportStoragePort.put`, `ReportStatusPolicy.can_move`)
        raise NotImplementedError

    def _fail(self):
        """
        @method ExportReportTask._fail
        @story US-API06-007
        """
        # TODO: steps of ExportReportTask._fail as the LLD slice describes them
        raise NotImplementedError

