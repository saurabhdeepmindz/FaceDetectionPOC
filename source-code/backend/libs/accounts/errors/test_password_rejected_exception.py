"""
@file     libs/accounts/errors/test_password_rejected_exception.py
@module   Session and credentials
@description
  Unit test of the password refusal.
  In plain words: code, status, rule and no password in the text.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/libs/accounts/errors/test_password_rejected_exception.py
@lld-synced v0.1
@status   built
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-08
@contract C-LGN01-07
"""
import pytest

from libs.accounts.errors.password_rejected_exception import RULES, PasswordRejectedException
from libs.common import BaseApiException


class TestPasswordRejectedException:
    def test_code_status_and_rule(self):
        """@tc TC-LGN01-008-J01"""
        e = PasswordRejectedException("common_password", "Choose another.")
        assert isinstance(e, BaseApiException) and (e.code, e.http_status, e.rule, e.hint) == ("PASSWORD_REJECTED", 422, "common_password", "Choose another.")
        assert str(e) == "PASSWORD_REJECTED" and e.issues == [{"field": "new_password", "rule": "common_password"}]

    @pytest.mark.parametrize("rule", RULES)
    def test_every_named_rule_is_accepted(self, rule):
        """@tc TC-LGN01-008-P01"""
        assert PasswordRejectedException(rule).rule == rule

    def test_an_unknown_rule_is_a_programming_error(self):
        """@tc TC-LGN01-008-S01"""
        with pytest.raises(ValueError):
            PasswordRejectedException("hunter2")
