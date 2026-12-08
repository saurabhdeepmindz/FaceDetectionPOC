"""
@file     libs/accounts/errors/test_link_invalid_exception.py
@module   Session and credentials
@description
  Tests of LinkInvalidException.
  In plain words: code, status, one message.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-10
"""
from libs.accounts.errors.link_invalid_exception import LinkInvalidException
from libs.common import BaseApiException


class TestLinkInvalidException:
    def test_code_and_status(self):
        """@tc TC-LGN01-007-J01"""
        e = LinkInvalidException()
        assert isinstance(e, BaseApiException) and (e.code, e.http_status) == ("LINK_INVALID", 410)

    def test_the_text_does_not_say_why(self):
        """@tc TC-LGN01-007-P01"""
        e = LinkInvalidException()
        assert str(e) == "LINK_INVALID" and e.hint is None
        for word in ("used", "cancelled", "unknown", "found"):
            assert word not in e.message
