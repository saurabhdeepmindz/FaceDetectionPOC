"""
@file     apps/admin_api/schemas/auth/test_reset_request_schema.py
@module   Admin API
@description
  Tests of the reset request body.
  In plain words: good bodies, wrong types, lengths and kinds, and extra fields.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-02
@contract C-LGN01-10
@owasp   A03 AC-SEC-LGN-01-13
"""
import pytest
from pydantic import ValidationError

from apps.admin_api.schemas.auth.reset_request_schema import ResetRequestSchema


class TestResetRequestSchema:
    def test_a_username_and_the_default_kind(self):
        """@tc TC-LGN01-010-J01"""
        body = ResetRequestSchema(username="  meera@abc.example ")
        assert (body.username, body.kind) == ("meera@abc.example", "password")

    @pytest.mark.parametrize("kind", ["password", "second_factor", "both"])
    def test_the_three_kinds(self, kind):
        """@tc TC-LGN01-010-J01"""
        assert ResetRequestSchema(username="a", kind=kind).kind == kind

    @pytest.mark.parametrize("bad", ["", "   ", "a" * 255, "a\nb", "a\x00b", "a\x7fb"])
    def test_a_username_of_another_form_is_refused(self, bad):
        """@tc TC-LGN01-010-E03"""
        with pytest.raises(ValidationError):
            ResetRequestSchema(username=bad)

    def test_wrong_types_kinds_and_extra_fields_are_refused(self):
        """@tc TC-LGN01-010-E03"""
        for body in ({"username": 5}, {"username": None}, {}, {"username": "a", "kind": "sms"}, {"username": "a", "email": "x@y.z"}):
            with pytest.raises(ValidationError):
                ResetRequestSchema(**body)
