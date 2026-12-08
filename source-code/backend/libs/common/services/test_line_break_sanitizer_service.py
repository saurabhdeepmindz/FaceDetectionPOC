"""
@file     libs/common/services/test_line_break_sanitizer_service.py
@module   Input validation
@description
  unit and security tests of LineBreakSanitizerService.
  In plain words: unit and security tests of LineBreakSanitizerService.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/test_line_break_sanitizer_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-006
@subtask  ST-SEC01-006-BE-02
"""

import email
import logging

import pytest

from libs.common.services.line_break_sanitizer_service import LineBreakSanitizerService

HOSTILE = [
    "ok\r\nBcc: attacker@example.test",
    "ok\nX-Injected: 1",
    "ok\rX-Injected: 1",
    "ok\u2028X-Injected: 1",
    "ok\u2029X-Injected: 1",
    "ok\x85X-Injected: 1",
    "ok\x0bX-Injected: 1",
    "ok\x0cX-Injected: 1",
    "ok\x00X-Injected: 1",
]


class _Capture(logging.Handler):
    def __init__(self):
        super().__init__()
        self.lines = []

    def emit(self, record):
        self.lines.append(self.format(record))


class TestLineBreakSanitizerService:
    """
    @class TestLineBreakSanitizerService
    @story US-SEC01-006
    @subtask ST-SEC01-006-BE-02
    In plain words: the tests that line breaks never reach a header, a log line or an e-mail header.
    """

    @pytest.mark.parametrize("value", HOSTILE)
    def test_clean_removes_line_breaks_and_controls(self, value):
        """
        @tc -
        @story US-SEC01-006
        @ac AC-SEC01-006-02
        In plain words: CR, LF, vertical tab, form feed, null and the Unicode line separators are all removed.
        """
        cleaned = LineBreakSanitizerService().clean(value)
        assert cleaned.startswith("ok")
        assert len(cleaned.splitlines()) == 1
        assert not any(ord(c) < 32 or 127 <= ord(c) <= 159 or c in "\u2028\u2029" for c in cleaned)

    def test_clean_keeps_ordinary_text_unchanged(self):
        """
        @tc -
        @story US-SEC01-006
        @ac AC-SEC01-006-02
        In plain words: normal text, spaces and non-English letters are not touched.
        """
        text = "Front Gate 2 - caf\u00e9 \u4e2d\u6587"
        assert LineBreakSanitizerService().clean(text) == text

    def test_clean_handles_none_and_non_text(self):
        """
        @tc -
        @story US-SEC01-006
        @ac AC-SEC01-006-02
        In plain words: nothing becomes empty text and a number becomes plain text; neither fails.
        """
        assert LineBreakSanitizerService().clean(None) == ""
        assert LineBreakSanitizerService().clean(42) == "42"

    def test_clean_all_cleans_values_and_keys_and_does_not_change_input(self):
        """
        @tc -
        @story US-SEC01-006
        @ac AC-SEC01-006-02
        In plain words: every value and name in a mapping is cleaned, including nested ones, and the input stays as it was.
        """
        source = {"Subject\r\nBcc": "a\r\nb", "tags": ["x\ny", 5], "inner": {"k": "v\r"}}
        out = LineBreakSanitizerService().clean_all(source)
        assert out == {"SubjectBcc": "ab", "tags": ["xy", 5], "inner": {"k": "v"}}
        assert source["Subject\r\nBcc"] == "a\r\nb"

    def test_clean_all_of_empty_mapping_is_empty(self):
        """
        @tc -
        @story US-SEC01-006
        @ac AC-SEC01-006-02
        In plain words: an empty mapping gives an empty mapping.
        """
        assert LineBreakSanitizerService().clean_all({}) == {}

    @pytest.mark.security
    def test_tc_sec01_006_s02(self):
        """
        @tc TC-SEC01-006-S02
        @story US-SEC01-006
        @ac AC-SEC01-006-02
        @owasp A03 AC-SEC-PLT-17
        In plain words: a value with line breaks put in a response header, a log line or an e-mail header makes
        no extra header, no extra log entry and no extra recipient.
        """
        sanitizer = LineBreakSanitizerService()
        for value in HOSTILE:
            fields = sanitizer.clean_all({"X-Request-Name": value, "Subject": value})
            raw_mail = "\r\n".join(f"{k}: {v}" for k, v in {"To": "owner@example.test", **fields}.items()) + "\r\n\r\nbody"
            message = email.message_from_string(raw_mail)
            assert sorted(message.keys()) == ["Subject", "To", "X-Request-Name"]
            assert message.get_all("To") == ["owner@example.test"]
            assert message.get("Bcc") is None and message.get("X-Injected") is None
            handler = _Capture()
            handler.setFormatter(logging.Formatter("%(message)s"))
            logger = logging.getLogger("test.s02." + str(abs(hash(value))))
            logger.addHandler(handler)
            logger.propagate = False
            logger.warning("login name=%s", fields["Subject"])
            assert len(handler.lines) == 1 and len(handler.lines[0].splitlines()) == 1
