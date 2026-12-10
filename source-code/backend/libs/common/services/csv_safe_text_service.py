"""
@file     libs/usage/services/csv_safe_text_service.py
@module   Common
@description
  CsvSafeTextService.
  In plain words: a cell that a spreadsheet could run as a formula is made plain text, and a comma, a quote or a line break is quoted, so a tenant name can do no harm in an exported file.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-003, US-PLT03-004
@subtask  ST-PLT03-004-BE-01
@contract C-PLT03-01, C-PLT03-02
@owasp   A01 A03 A04 AC-SEC-PLT-07-01
"""
FORMULA_STARTS = ("=", "+", "-", "@", "\t", "\r")


class CsvSafeTextService:
    """
    @class CsvSafeTextService
    @story US-PLT03-004
    @subtask ST-PLT03-004-BE-01
    @owasp A03 AC-SEC-PLT-07-03
    In plain words: `safe_cell` makes one value safe; `line` joins cells into one CSV line.
    @dependencies none
    Class RTM: US-PLT03-004 | ST-PLT03-004-BE-01 | C-PLT03-02 | A03 AC-SEC-PLT-07-03
    """

    @staticmethod
    def safe_cell(value: object) -> str:
        text = str(value)
        if text.startswith(FORMULA_STARTS):
            text = "'" + text
        if any(c in text for c in ',"\r\n'):
            text = '"' + text.replace('"', '""') + '"'
        return text

    @classmethod
    def line(cls, cells: list[object]) -> str:
        return ",".join(cls.safe_cell(c) for c in cells)
