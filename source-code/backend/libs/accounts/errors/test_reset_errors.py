"""
@file     libs/accounts/errors/test_reset_errors.py
@module   Accounts
@description
  Tests of the two reset refusals.
  In plain words: codes and statuses.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-011
@subtask  ST-LGN01-011-BE-04
@contract C-LGN01-11
"""
from libs.accounts.errors.already_decided_exception import AlreadyDecidedException
from libs.accounts.errors.reset_request_not_found_exception import ResetRequestNotFoundException


class TestResetErrors:
    def test_codes_and_statuses(self):
        """@tc TC-LGN01-011-E01"""
        assert (AlreadyDecidedException.code, AlreadyDecidedException.http_status) == ("ALREADY_DECIDED", 409)
        assert (ResetRequestNotFoundException.code, ResetRequestNotFoundException.http_status) == ("RESET_REQUEST_NOT_FOUND", 404)
