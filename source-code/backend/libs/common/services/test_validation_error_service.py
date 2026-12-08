"""
@file     libs/common/services/test_validation_error_service.py
@module   Input handling
@description
  Unit tests of the validation error service.
  In plain words: the field and the rule are named; the value, the message and a hostile key are not echoed.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/test_validation_error_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-04
@owasp   A03 AC-SEC-PLT-12
"""
import pytest
from pydantic import BaseModel, ConfigDict, Field, ValidationError

from libs.common.errors.invalid_request_exception import InvalidRequestException
from libs.common.services.validation_error_service import MAX_ISSUES, ValidationErrorService

PROBE = "probe_value_5821"


class _Line(BaseModel):
    model_config = ConfigDict(extra="forbid")
    qty: int = Field(ge=1, le=10)


class _Body(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=3, max_length=5)
    lines: list[_Line]


def _errors(**data):
    with pytest.raises(ValidationError) as caught:
        _Body(**data)
    return caught.value.errors()


class TestValidationErrorService:
    """
    @class TestValidationErrorService
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-04
    @owasp A03 AC-SEC-PLT-12
    In plain words: the unit tests of this piece (the security case TC-SEC01-005-S01 is in tests/security/test_input_validation.py).
    """

    def test_names_the_field_and_the_rule(self):
        """
        @tc -
        @story US-SEC01-005
        """
        issues = ValidationErrorService().issues(_errors(name="x", lines=[]))
        assert issues == [("name", "string_too_short")]

    def test_nested_and_list_fields_get_a_path(self):
        """
        @tc -
        @story US-SEC01-005
        """
        issues = ValidationErrorService().issues(_errors(name="abc", lines=[{"qty": 1}, {"qty": 99}]))
        assert issues == [("lines[1].qty", "less_than_equal")]

    def test_the_source_word_is_dropped_but_a_field_of_that_name_is_kept_deeper(self):
        """
        @tc -
        @story US-SEC01-005
        """
        service = ValidationErrorService()
        assert service.issues([{"loc": ("query", "sort"), "type": "enum"}]) == [("sort", "enum")]
        assert service.issues([{"loc": ("body", "query"), "type": "missing"}]) == [("query", "missing")]

    def test_the_sent_value_and_the_message_are_never_read(self):
        """
        @tc -
        @story US-SEC01-005
        """
        errors = [{"loc": ("body", "count"), "msg": PROBE, "input": PROBE, "ctx": {"x": PROBE}, "type": "int_parsing"}]
        assert PROBE not in str(ValidationErrorService().issues(errors))

    def test_an_unknown_key_chosen_by_the_sender_is_made_safe(self):
        """
        @tc -
        @story US-SEC01-005
        In plain words: a key with a line break, markup or 500 characters cannot come back in the answer as it was.
        """
        errors = _errors(name="abc", lines=[], **{"evil\r\nX-Injected: 1<script>" + "k" * 500: 1})
        ((field, rule),) = ValidationErrorService().issues(errors)
        assert rule == "extra_forbidden" and len(field) <= 64
        assert not set(field) & set("\r\n<>: ")

    def test_repeats_are_dropped_and_the_list_is_capped(self):
        """
        @tc -
        @story US-SEC01-005
        """
        service = ValidationErrorService()
        same = [{"loc": ("body", "a"), "type": "missing"}] * 5
        assert service.issues(same) == [("a", "missing")]
        many = [{"loc": ("body", f"f{i}"), "type": "missing"} for i in range(500)]
        assert len(service.issues(many)) == MAX_ISSUES

    @pytest.mark.parametrize("error", [None, 5, "text", {}, {"loc": None}, {"loc": ("body",)}, {"loc": (None, object())}])
    def test_a_strange_error_never_breaks_the_service(self, error):
        """
        @tc -
        @story US-SEC01-005
        """
        (field, rule), = ValidationErrorService().issues([error])
        assert field and rule

    def test_to_field_issues_raises_the_400_error_with_the_issues(self):
        """
        @tc -
        @story US-SEC01-005
        """
        with pytest.raises(InvalidRequestException) as caught:
            ValidationErrorService().to_field_issues(_errors(name="x", lines=[]))
        assert (caught.value.http_status, caught.value.code) == (400, "INVALID_REQUEST")
        assert caught.value.issues == [{"field": "name", "rule": "string_too_short"}]
