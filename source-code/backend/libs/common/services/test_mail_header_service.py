"""
@file     libs/common/services/test_mail_header_service.py
@module   Input handling
@description
  Tests of the mail header service: one plain address, no line break, no second recipient.
  In plain words: a header value never carries a line break or a second recipient.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/test_mail_header_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-006
@subtask  ST-SEC01-006-BE-03
"""
import pytest

from libs.common.errors.invalid_request_exception import InvalidRequestException
from libs.common.services.mail_header_service import MailHeaderService


class TestMailHeaderService:
    """
    @class TestMailHeaderService
    @story US-SEC01-006
    @subtask ST-SEC01-006-BE-03
    In plain words: the tests of this piece (supporting, no TC id).
    """

    def test_plain_address_and_subject_pass(self):
        """
        @tc -
        @story US-SEC01-006
        """
        out = MailHeaderService().build("a.b+c@example.org", "Reset your password")
        assert out == {"To": "a.b+c@example.org", "Subject": "Reset your password"}

    @pytest.mark.parametrize(
        "address",
        [
            "a@example.org\r\nBcc: x@evil.org",
            "a@example.org\nBcc: x@evil.org",
            "a@example.org,b@example.org",
            "a@example.org;b@example.org",
            "a@example.org b@example.org",
            "Name <a@example.org>",
            '"a b"@example.org',
            "a@@example.org",
            "no-at-sign",
            "",
            "a@example.org\x00",
            "a@" + "x" * 260 + ".org",
        ],
    )
    def test_unsafe_address_is_refused(self, address):
        """
        @tc -
        @story US-SEC01-006
        In plain words: a line break, a second recipient or a display-name form is refused, value not echoed.
        """
        with pytest.raises(InvalidRequestException) as caught:
            MailHeaderService().build(address, "Hello")
        assert caught.value.issues == [{"field": "to", "rule": "single_plain_address"}]
        assert not address or address not in str(caught.value)

    def test_non_text_address_is_refused(self):
        """
        @tc -
        @story US-SEC01-006
        """
        with pytest.raises(InvalidRequestException):
            MailHeaderService().build(None, "Hello")  # type: ignore[arg-type]

    def test_subject_loses_line_breaks(self):
        """
        @tc -
        @story US-SEC01-006
        In plain words: a subject cannot start a new header.
        """
        out = MailHeaderService().build("a@example.org", "Hi\r\nBcc: x@evil.org")
        assert "\r" not in out["Subject"] and "\n" not in out["Subject"]

    def test_subject_is_capped(self):
        """
        @tc -
        @story US-SEC01-006
        """
        assert len(MailHeaderService().build("a@example.org", "s" * 500)["Subject"]) == 200
