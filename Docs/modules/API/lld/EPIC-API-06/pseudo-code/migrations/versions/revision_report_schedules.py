"""
@file     migrations/versions/revision_report_schedules.py
@module   Front-end shared pieces
@description
  Schedule a report for named users.
  In plain words: Schedule a report for named users. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/migrations/versions/revision_report_schedules.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-009
@subtask  ST-API06-009-BE-11
@contract C-API06-09, C-API06-10
"""

class ReportSchedulesMigration:
    """
    @class ReportSchedulesMigration
    @story US-API06-009
    @subtask ST-API06-009-BE-11
    @contract C-API06-09, C-API06-10
    In plain words: Schedule a report for named users.
    @dependencies none
    Class RTM: US-API06-009 | ST-API06-009-BE-11 | C-API06-09, C-API06-10
    """

    def upgrade(self):
        """
        @method ReportSchedulesMigration.upgrade
        @story US-API06-009
        """
        # TODO: steps of ReportSchedulesMigration.upgrade as the LLD slice describes them
        raise NotImplementedError

    def downgrade(self):
        """
        @method ReportSchedulesMigration.downgrade
        @story US-API06-009
        """
        # TODO: steps of ReportSchedulesMigration.downgrade as the LLD slice describes them
        raise NotImplementedError

