"""
@file     libs/accounts/errors/test_invalid_credentials_exception.py
@module   Access control
@description  Tests of InvalidCredentialsException.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-06
"""
from libs.accounts.errors.invalid_credentials_exception import InvalidCredentialsException


class TestInvalidCredentialsException:
    def test_fixed_code_status_and_message(self):
        """@tc TC-LGN01-001-S01"""
        a, b = InvalidCredentialsException("wrong password"), InvalidCredentialsException("unknown user")
        assert (a.code, a.http_status) == ("INVALID_CREDENTIALS", 401) and a.message == b.message

    def test_reason_is_kept_for_the_log_but_not_in_the_message(self):
        """@tc TC-LGN01-001-S01"""
        e = InvalidCredentialsException("wrong password")
        assert e.reason == "wrong password" and "password is not" in e.message and "wrong password" not in str(e.message)
