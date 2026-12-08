"""
@file     libs/common/models/test_strict_request_model.py
@module   Input handling
@description
  Unit tests of the strict request base class.
  In plain words: unknown fields, control characters and over-long text are refused; plain text is trimmed and accepted.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/test_strict_request_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-01
@owasp   A03 AC-SEC-PLT-12
"""
import pytest
from pydantic import Field, ValidationError

from libs.common.models.strict_request_model import MAX_STRING, StrictRequestModel


class Item(StrictRequestModel):
    name: str
    tags: list[str] = []
    meta: dict[str, str] = {}
    note: str = Field(default="", max_length=10)


class TestStrictRequestModel:
    """
    @class TestStrictRequestModel
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-01
    @owasp A03 AC-SEC-PLT-12
    In plain words: the unit tests of this piece (the security case is in tests/security/test_input_validation.py).
    """

    def test_a_plain_body_is_accepted_and_text_is_trimmed(self):
        """
        @tc -
        @story US-SEC01-005
        """
        assert Item(name="  Acme Ltd  ", tags=[" a "]).name == "Acme Ltd"

    def test_an_unknown_field_is_refused(self):
        """
        @tc -
        @story US-SEC01-005
        In plain words: no field the schema does not name gets in (no mass assignment).
        """
        with pytest.raises(ValidationError) as caught:
            Item(name="x", is_admin=True)
        assert any(e["type"] == "extra_forbidden" for e in caught.value.errors())

    @pytest.mark.parametrize("text", ["a\x00b", "a\x07b", "a\x1bb", "a\nb", "a\rb", "a\tb", "a\u202eb", "a\u200bb", "a\u2028b", "a\u0085b"])
    def test_control_and_hidden_characters_are_refused(self, text):
        """
        @tc -
        @story US-SEC01-005
        """
        with pytest.raises(ValidationError):
            Item(name=text)

    def test_control_characters_are_refused_inside_lists_and_objects(self):
        """
        @tc -
        @story US-SEC01-005
        """
        with pytest.raises(ValidationError):
            Item(name="x", tags=["fine", "bad\x00"])
        with pytest.raises(ValidationError):
            Item(name="x", meta={"key": "bad\nvalue"})
        with pytest.raises(ValidationError):
            Item(name="x", meta={"bad\rkey": "v"})

    def test_every_string_has_a_length_limit_and_a_field_can_set_its_own(self):
        """
        @tc -
        @story US-SEC01-005
        """
        assert Item(name="x" * MAX_STRING).name
        with pytest.raises(ValidationError):
            Item(name="x" * (MAX_STRING + 1))
        with pytest.raises(ValidationError):
            Item(name="x", note="n" * 11)

    def test_the_value_is_not_echoed_in_the_error_text_of_a_control_character(self):
        """
        @tc -
        @story US-SEC01-005
        """
        with pytest.raises(ValidationError) as caught:
            Item(name="secret-text\x00")
        assert "control characters are not allowed" in str(caught.value.errors()[0]["msg"])

    def test_the_check_method_can_be_used_on_its_own(self):
        """
        @tc -
        @story US-SEC01-005
        """
        assert Item.reject_control_characters("fine") == "fine"
        assert Item.reject_control_characters(5) == 5
        with pytest.raises(ValueError):
            Item.reject_control_characters("bad\x00")
