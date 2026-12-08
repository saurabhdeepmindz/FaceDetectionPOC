"""
@file     libs/usage/services/usage_export_service.py
@module   Input handling
@description
  Export the usage of a chosen period as CSV.
  In plain words: Export the usage of a chosen period as CSV. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@lld-file docs/modules/TEN/lld/EPIC-TEN-08/LLD-EPIC-TEN-08-tenant-usage-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-08/pseudo-code/libs/usage/services/usage_export_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN08-002
@subtask  ST-TEN08-002-BE-04
@contract C-TEN08-02
"""

class UsageExportService:
    """
    @class UsageExportService
    @story US-TEN08-002
    @subtask ST-TEN08-002-BE-04
    @contract C-TEN08-02
    @owasp A09 AC-SEC-TEN-15-09
    In plain words: Export the usage of a chosen period as CSV.
    @dependencies none
    Class RTM: US-TEN08-002 | ST-TEN08-002-BE-04 | C-TEN08-02 | A09 AC-SEC-TEN-15-09
    """

    def export_rows(self):
        """
        @method UsageExportService.export_rows
        @story US-TEN08-002
        """
        # TODO: An export, a refused request and a cross-tenant attempt are audited (who, period, when, result)
        raise NotImplementedError

    def record_export(self):
        """
        @method UsageExportService.record_export
        @story US-TEN08-002
        """
        # TODO: An export, a refused request and a cross-tenant attempt are audited (who, period, when, result)
        raise NotImplementedError

