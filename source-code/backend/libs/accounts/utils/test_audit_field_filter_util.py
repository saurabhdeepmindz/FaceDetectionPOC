"""
@file     libs/accounts/utils/test_audit_field_filter_util.py
@module   Audit
@description
  Tests of AuditFieldFilter.
  In plain words: secret names are removed at every depth; plain names stay.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-006
@subtask  ST-LGN01-006-BE-03
@contract -
"""
import pytest

from libs.accounts.utils.audit_field_filter_util import AuditFieldFilter


class TestAuditFieldFilter:
    @pytest.mark.parametrize("name", ["password", "Password", "new_password", "code", "mfa-code", "otp", "refreshToken", "access_token",
                                      "secret", "totp_seed", "Cookie", "Authorization", "password_hash", "session"])
    def test_secret_names_are_removed(self, name):
        """@tc TC-LGN01-006-S01"""
        assert AuditFieldFilter().strip_secrets({name: "x", "event": "sign_in_ok"}) == {"event": "sign_in_ok"}

    def test_nested_and_listed_secrets_are_removed(self):
        """@tc TC-LGN01-006-S01"""
        out = AuditFieldFilter().strip_secrets({"a": {"password": "p", "keep": 1}, "b": [{"code": "123456", "ok": True}]})
        assert out == {"a": {"keep": 1}, "b": [{"ok": True}]}

    def test_role_code_and_plain_fields_stay(self):
        """@tc TC-LGN01-006-S01"""
        d = {"role_code": 3, "event": "locked", "reason": "limit"}
        assert AuditFieldFilter().strip_secrets(d) == d

    def test_the_input_is_not_changed_and_odd_input_gives_empty(self):
        """@tc TC-LGN01-006-S01"""
        d = {"password": "p"}
        AuditFieldFilter().strip_secrets(d)
        assert d == {"password": "p"} and AuditFieldFilter().strip_secrets(None) == {} == AuditFieldFilter().strip_secrets("x")
