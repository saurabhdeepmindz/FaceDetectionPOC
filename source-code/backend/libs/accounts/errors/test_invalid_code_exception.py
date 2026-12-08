"""
@file     libs/accounts/errors/test_invalid_code_exception.py
@module   Access control
@description  Tests of InvalidCodeException.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-08
"""
from libs.accounts.errors.invalid_code_exception import InvalidCodeException


class TestInvalidCodeException:
    def test_one_code_status_and_message_for_every_reason(self):
        """@tc TC-LGN01-002-J02"""
        a, b = InvalidCodeException("expired"), InvalidCodeException("reused")
        assert (a.code, a.http_status, a.message) == ("INVALID_CODE", 401, b.message) and a.reason == "expired"
