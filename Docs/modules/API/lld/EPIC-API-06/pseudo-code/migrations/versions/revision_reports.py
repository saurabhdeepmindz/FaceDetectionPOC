"""
@file     migrations/versions/revision_reports.py
@module   Configuration and delivery
@description
  Request a report.
  In plain words: Request a report. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/migrations/versions/revision_reports.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-006
@subtask  ST-API06-006-BE-16
@contract C-API06-06
"""

class ReportsMigration:
    """
    @class ReportsMigration
    @story US-API06-006
    @subtask ST-API06-006-BE-16
    @contract C-API06-06
    In plain words: Request a report.
    @dependencies none
    Class RTM: US-API06-006 | ST-API06-006-BE-16 | C-API06-06
    """

    def upgrade(self):
        """
        @method ReportsMigration.upgrade
        @story US-API06-006
        """
        # TODO: steps of ReportsMigration.upgrade as the LLD slice describes them
        raise NotImplementedError

    def downgrade(self):
        """
        @method ReportsMigration.downgrade
        @story US-API06-006
        """
        # TODO: steps of ReportsMigration.downgrade as the LLD slice describes them
        raise NotImplementedError

