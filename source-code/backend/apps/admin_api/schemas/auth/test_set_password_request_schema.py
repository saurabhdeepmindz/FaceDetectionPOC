"""
@file     apps/admin_api/schemas/auth/test_set_password_request_schema.py
@module   Session and credentials
@description
  Unit tests of the set-password body.
  In plain words: type, length, match and extra fields.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/test_set_password_request_schema.py
@lld-synced v0.1
@status   built
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-02
@contract C-LGN01-07
@owasp   A03 AC-SEC-LGN-01-13
"""
import pytest
from pydantic import ValidationError

from apps.admin_api.schemas.auth.set_password_request_schema import MAX_CHARS, SetPasswordRequestSchema

GOOD = "a long enough phrase 1!"
NUMBER = 12**12


class TestSetPasswordRequestSchema:
    def test_matching_texts_are_accepted_and_not_trimmed(self):
        """@tc TC-LGN01-008-S03"""
        body = SetPasswordRequestSchema(new_password=" " + GOOD + " ", repeat_password=" " + GOOD + " ")
        assert body.new_password == " " + GOOD + " "
        assert SetPasswordRequestSchema(new_password="p" * MAX_CHARS, repeat_password="p" * MAX_CHARS)

    def test_a_very_long_text_is_refused_naming_the_field(self):
        """@tc TC-LGN01-008-S03"""
        with pytest.raises(ValidationError) as caught:
            SetPasswordRequestSchema(new_password="p" * (MAX_CHARS + 1), repeat_password="p" * (MAX_CHARS + 1))
        assert {e["loc"][0] for e in caught.value.errors()} >= {"new_password"}

    @pytest.mark.parametrize("body", [
        {"new_password": NUMBER, "repeat_password": NUMBER},
        {"new_password": None, "repeat_password": None},
        {"new_password": ["a"], "repeat_password": ["a"]},
        {"new_password": "", "repeat_password": ""},
        {"new_password": GOOD},
        {"repeat_password": GOOD},
        {"new_password": GOOD, "repeat_password": GOOD, "username": "x"},
    ])
    def test_a_wrong_type_missing_empty_or_extra_field_is_refused(self, body):
        """@tc TC-LGN01-008-S03"""
        with pytest.raises(ValidationError):
            SetPasswordRequestSchema(**body)

    def test_a_different_repeat_is_refused_without_echoing_it(self):
        """@tc TC-LGN01-008-S03"""
        with pytest.raises(ValidationError) as caught:
            SetPasswordRequestSchema(new_password=GOOD, repeat_password=GOOD + "x")
        assert GOOD not in caught.value.json(include_input=False)

    def test_a_control_character_is_refused(self):
        """@tc TC-LGN01-008-S03"""
        with pytest.raises(ValidationError):
            SetPasswordRequestSchema(new_password=GOOD + "\n", repeat_password=GOOD + "\n")
