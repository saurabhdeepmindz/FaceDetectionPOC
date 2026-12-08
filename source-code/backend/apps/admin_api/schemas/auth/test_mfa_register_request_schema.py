"""
@file     apps/admin_api/schemas/auth/test_mfa_register_request_schema.py
@module   Session and credentials
@description
  Unit tests of the registration body.
  In plain words: six digits only.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/test_mfa_register_request_schema.py
@lld-synced v0.1
@status   built
@story    US-LGN01-009
@subtask  ST-LGN01-009-BE-02
@contract C-LGN01-09
@owasp   A03 AC-SEC-LGN-01-05
"""
import pytest
from pydantic import ValidationError

from apps.admin_api.schemas.auth.mfa_register_request_schema import MfaRegisterRequestSchema


class TestMfaRegisterRequestSchema:
    def test_six_digits_are_accepted(self):
        """@tc TC-LGN01-009-J01"""
        assert MfaRegisterRequestSchema(code="012345").code == "012345"

    @pytest.mark.parametrize("bad", ["", "12345", "1234567", "12345a", " 12345", "12345 ", "12345\n", "\u0661\u0662\u0663\u0664\u0665\u0666", "12 456"])
    def test_anything_else_is_refused(self, bad):
        """@tc TC-LGN01-009-P01"""
        with pytest.raises(ValidationError):
            MfaRegisterRequestSchema(code=bad)

    def test_a_number_or_extra_field_is_refused(self):
        """@tc TC-LGN01-009-P01"""
        for body in ({"code": 123456}, {}, {"code": "123456", "x": 1}):
            with pytest.raises(ValidationError):
                MfaRegisterRequestSchema(**body)
