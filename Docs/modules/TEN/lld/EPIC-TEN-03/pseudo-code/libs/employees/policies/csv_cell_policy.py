"""
@file     libs/employees/policies/csv_cell_policy.py
@module   Session and credentials
@description
  Tenant Admin starts a bulk upload of photos and a list (server).
  In plain words: Tenant Admin starts a bulk upload of photos and a list (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/libs/employees/policies/csv_cell_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-003
@subtask  ST-TEN03-003-BE-07
@contract C-TEN03-03
"""

class CsvCellPolicy:
    """
    @class CsvCellPolicy
    @story US-TEN03-003
    @subtask ST-TEN03-003-BE-07
    @contract C-TEN03-03
    @owasp A03 AC-SEC-TEN-10-05
    In plain words: Tenant Admin starts a bulk upload of photos and a list (server).
    @dependencies none
    Class RTM: US-TEN03-003 | ST-TEN03-003-BE-07 | C-TEN03-03 | A03 AC-SEC-TEN-10-05
    """

    def check_cell(self):
        """
        @method CsvCellPolicy.check_cell
        @story US-TEN03-003
        """
        # TODO: List cells with a wrong column, wrong type, too long, a line break or a leading = + - @ are refused naming row and field; stored as text, never as a formula
        raise NotImplementedError

