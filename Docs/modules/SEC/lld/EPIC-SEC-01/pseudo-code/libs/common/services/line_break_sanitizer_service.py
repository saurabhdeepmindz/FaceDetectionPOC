"""
@file     libs/common/services/line_break_sanitizer_service.py
@module   Input handling
@description
  removes CR, LF and other control characters.
  In plain words: removes CR, LF and other control characters. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/line_break_sanitizer_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-006
@subtask  ST-SEC01-006-BE-02
"""

class LineBreakSanitizerService:
    """
    @class LineBreakSanitizerService
    @story US-SEC01-006
    @subtask ST-SEC01-006-BE-02
    @owasp A03 AC-SEC-PLT-17
    In plain words: removes CR, LF and other control characters.
    @dependencies none
    Class RTM: US-SEC01-006 | ST-SEC01-006-BE-02 | no contract | A03 AC-SEC-PLT-17
    """

    def clean(self, value):
        """
        @method LineBreakSanitizerService.clean
        @story US-SEC01-006
        """
        # TODO: Line breaks removed from values that go into headers, logs and e-mail
        raise NotImplementedError

    def clean_all(self, mapping):
        """
        @method LineBreakSanitizerService.clean_all
        @story US-SEC01-006
        """
        # TODO: Line breaks removed from values that go into headers, logs and e-mail
        raise NotImplementedError

