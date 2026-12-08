"""
@file     libs/reports/policies/csv_cell_policy.py
@module   Security test set
@description
  Download a report file safely.
  In plain words: Download a report file safely. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-06/pseudo-code/libs/reports/policies/csv_cell_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-API06-008
@subtask  ST-API06-008-BE-01
@contract C-API06-08
"""

class CsvCellPolicy:
    """
    @class CsvCellPolicy
    @story US-API06-008
    @subtask ST-API06-008-BE-01
    @contract C-API06-08
    @owasp A03 AC-SEC-API-06-12
    In plain words: Download a report file safely.
    @dependencies none
    Class RTM: US-API06-008 | ST-API06-008-BE-01 | C-API06-08 | A03 AC-SEC-API-06-12
    """

    def neutralise(self):
        """
        @method CsvCellPolicy.neutralise
        @story US-API06-008
        """
        # TODO: step 1: Control (A03, AC-SEC-API-06-12): a text cell that starts with `=`, `+`, `-` or `@` (also after a tab or space) is written with a leading apostrophe-style prefix, so a spreadsheet shows it as plain text and runs no formula. Numbers are left as numbers.
        raise NotImplementedError

