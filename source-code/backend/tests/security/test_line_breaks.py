"""
@file     tests/security/test_line_breaks.py
@module   Input handling
@description
  Security test of line breaks: a value with a line break cannot add a response header, a log entry or an e-mail recipient.
  In plain words: a carriage return or line feed in a field is removed or refused before the field reaches a header, a log or a mail.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_line_breaks.py
@lld-synced v0.1
@status   built
@story    US-SEC01-006
@subtask  ST-SEC01-006-BE-04
@owasp   A03 AC-SEC-PLT-17
"""
import io
import logging

import pytest
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import PlainTextResponse
from starlette.routing import Route
from starlette.testclient import TestClient

from libs.common import InvalidRequestException, LineBreakSanitizerService, MailHeaderService

BREAKS = ["\r\n", "\n", "\r", "\x0b", "\x0c", "\x00", "\x85", "\u2028", "\u2029", "\x1b", "\r\n\r\n"]
ATTACKS = [f"value{b}X-Injected: yes{b}Set-Cookie: sid=evil" for b in BREAKS]
TRIPLE = ["\r", "\n", "\x00", "\x85", "\u2028", "\u2029"]


def _client() -> TestClient:
    clean = LineBreakSanitizerService()

    def echo(request: Request):
        value = request.query_params.get("v", "")
        return PlainTextResponse("ok", headers={"X-Echo": clean.clean(value)})

    return TestClient(Starlette(routes=[Route("/echo", echo)]))


class TestLineBreaks:
    """
    @class TestLineBreaks
    @story US-SEC01-006
    @subtask ST-SEC01-006-BE-04
    @owasp A03 AC-SEC-PLT-17
    In plain words: line breaks in input never become a new header, log line or mail recipient.
    """

    @pytest.mark.security
    @pytest.mark.parametrize("attack", ATTACKS, ids=[f"break{i}" for i in range(len(ATTACKS))])
    def test_no_extra_header_log_entry_or_recipient(self, attack):
        """
        @tc TC-SEC01-006-S02
        @story US-SEC01-006
        @ac AC-SEC01-006-02
        In plain words: with a line break in the value, (1) the response has the one header it should and no header the
        sender chose, (2) a log line stays one line, (3) the mail header has one To and the subject stays one line;
        and a second recipient is refused.
        """
        # (1) response header
        response = _client().get("/echo", params={"v": attack})
        assert "x-injected" not in response.headers and "set-cookie" not in response.headers
        assert set(response.headers) <= {"content-length", "content-type", "x-echo"}
        assert not set(response.headers["x-echo"]) & set("\r\n")
        # (2) log line
        stream = io.StringIO()
        logger = logging.getLogger(f"test.line_breaks.{id(stream)}")
        logger.propagate, logger.level = False, logging.INFO
        handler = logging.StreamHandler(stream)
        handler.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
        logger.addHandler(handler)
        logger.info("login failed for %s", LineBreakSanitizerService().clean(attack))
        lines = stream.getvalue().splitlines()
        assert len(lines) == 1 and stream.getvalue().count("\n") == 1
        # (3) mail header
        headers = MailHeaderService().build("user@example.com", attack)
        assert list(headers) == ["To", "Subject"] and headers["To"] == "user@example.com"
        assert not set(headers["Subject"]) & set(BREAKS_FLAT)
        # (4) a recipient with a break or a second address is refused
        for to in (f"user@example.com{attack}", "user@example.com,evil@example.com", "a@b.c\r\nBcc: evil@example.com", "user@example.com;evil@example.com"):
            with pytest.raises(InvalidRequestException):
                MailHeaderService().build(to, "subject")

    @pytest.mark.security
    def test_nested_values_are_cleaned_too(self):
        """
        @tc TC-SEC01-006-S02
        @story US-SEC01-006
        @ac AC-SEC01-006-02
        In plain words: a log record built from a mapping is cleaned in its keys, values and lists.
        """
        cleaned = LineBreakSanitizerService().clean_all({"na\nme": "a\r\nb", "items": ["x\ry", {"k\u2028": "v\u2029"}], "n": 5})
        flat = str(cleaned)
        assert not any(b in flat for b in TRIPLE) and "\\n" not in flat.replace("\\\\", "")
        assert cleaned["n"] == 5

    def test_the_text_that_is_not_a_break_is_kept(self):
        """
        @tc -
        @story US-SEC01-006
        In plain words: supporting test (no TC id): spaces, accents and ordinary text survive (a tab is a control character and goes).
        """
        text = "café smith, J.  (ok) ü中"
        assert LineBreakSanitizerService().clean(text) == text


BREAKS_FLAT = [c for b in BREAKS for c in b]
