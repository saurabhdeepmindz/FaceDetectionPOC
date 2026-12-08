"""
@file     libs/accounts/errors/test_forbidden_unlock_exception.py
@module   Access control
@description
  Tests of ForbiddenUnlockException.
  In plain words: 403 with one fixed code and message.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-003
@subtask  ST-LGN01-003-BE-08
@contract -
"""
from libs.accounts.errors.forbidden_unlock_exception import ForbiddenUnlockException


class TestForbiddenUnlockException:
    def test_403_with_a_fixed_code_and_message(self):
        """@tc TC-LGN01-003-P03"""
        e = ForbiddenUnlockException()
        assert (e.code, e.http_status) == ("FORBIDDEN_UNLOCK", 403) and "not allowed" in e.message

    def test_the_message_does_not_say_who_may_unlock(self):
        """@tc TC-LGN01-003-J03"""
        assert "administrator" not in ForbiddenUnlockException().message.lower()
