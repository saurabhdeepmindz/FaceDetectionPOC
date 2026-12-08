"""
@file     libs/reports/models/report_job_message_model.py
@module   Error handling
@description
  Report job, status and failure.
  In plain words: Report job, status and failure. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/reports/models/report_job_message_model.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-007
@subtask  ST-API06-007-BE-03
@contract C-API06-07
"""

class ReportJobMessage:
    """
    @class ReportJobMessage
    @story US-API06-007
    @subtask ST-API06-007-BE-03
    @contract C-API06-07
    @owasp A08 AC-SEC-API-06-15
    In plain words: Report job, status and failure.
    @dependencies JobQueuePort
    Class RTM: US-API06-007 | ST-API06-007-BE-03 | C-API06-07 | A08 AC-SEC-API-06-15
    """

    def from_json(self):
        """
        @method ReportJobMessage.from_json
        @story US-API06-007
        """
        # TODO: step 1: Control (A08, AC-SEC-API-06-15): the queue message is plain JSON with a schema (job id, tenant id); a message with any other field, code or object type is refused and the job is not run. (uses `JobQueuePort` (EPIC-SEC-01))
        raise NotImplementedError

    def to_json(self):
        """
        @method ReportJobMessage.to_json
        @story US-API06-007
        """
        # TODO: A report job message in the queue is plain data with a schema and carries no code or object type
        raise NotImplementedError

