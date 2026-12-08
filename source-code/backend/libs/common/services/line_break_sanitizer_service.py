"""
@file     libs/common/services/line_break_sanitizer_service.py
@module   Input validation
@description
  removes CR, LF and other control characters from values for headers, logs and e-mail.
  In plain words: removes CR, LF and other control characters from values for headers, logs and e-mail.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/line_break_sanitizer_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-006
@subtask  ST-SEC01-006-BE-02
"""

import unicodedata
from collections.abc import Mapping
from typing import Any

# Cc = control characters (CR, LF, VT, FF, NUL, NEL ...), Zl/Zp = Unicode line and paragraph separators.
_REMOVED = {"Cc", "Zl", "Zp"}


class LineBreakSanitizerService:
    """
    @class LineBreakSanitizerService
    @story US-SEC01-006
    @subtask ST-SEC01-006-BE-02
    @owasp A03 AC-SEC-PLT-17
    In plain words: removes CR, LF and other control characters so no extra header, log entry or recipient appears.
    @dependencies none
    Class RTM: US-SEC01-006 | ST-SEC01-006-BE-02 | no contract | A03 AC-SEC-PLT-17
    """

    def clean(self, value: Any) -> str:
        """
        @method LineBreakSanitizerService.clean
        @story US-SEC01-006
        Line breaks removed from values that go into headers, logs and e-mail (AC-SEC-PLT-17).
        """
        text = "" if value is None else str(value)
        return "".join(c for c in text if unicodedata.category(c) not in _REMOVED)

    def clean_all(self, mapping: Mapping[str, Any]) -> dict[str, Any]:
        """
        @method LineBreakSanitizerService.clean_all
        @story US-SEC01-006
        Returns a new mapping; text values and names are cleaned, nested mappings and lists too.
        """
        return {self.clean(k): self._clean_item(v) for k, v in mapping.items()}

    def _clean_item(self, item: Any) -> Any:
        if isinstance(item, str):
            return self.clean(item)
        if isinstance(item, Mapping):
            return self.clean_all(item)
        if isinstance(item, (list, tuple)):
            return type(item)(self._clean_item(i) for i in item)
        return item
