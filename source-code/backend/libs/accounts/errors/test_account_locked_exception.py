"""
@file     libs/accounts/errors/test_account_locked_exception.py
@module   Access control
@description  Tests of AccountLockedException (a supporting test, no case id of its own).
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-07
"""
from libs.accounts.errors.account_locked_exception import AccountLockedException
from libs.common import BaseApiException


class TestAccountLockedException:
    def test_it_is_not_an_api_error_so_it_cannot_reach_the_caller(self):
        """@tc TC-LGN01-001-S01"""
        e = AccountLockedException("u1")
        assert not isinstance(e, BaseApiException) and not hasattr(e, "http_status") and e.user_id == "u1"
