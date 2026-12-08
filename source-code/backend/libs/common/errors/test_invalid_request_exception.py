"""
@file     libs/common/errors/test_invalid_request_exception.py
@module   Input handling
@description
  Test of the invalid-request refusal.
  In plain words: Test of the invalid-request refusal.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-05
"""
from libs.common.errors.base_exception import BaseApiException
from libs.common.errors.invalid_request_exception import InvalidRequestException


class TestInvalidRequestException:
    """
    @class TestInvalidRequestException
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-05
    In plain words: supporting tests, no TC id.
    """

    def test_fixed_code_status_message(self):
        """
        @tc -
        @story US-SEC01-005
        """
        exc = InvalidRequestException()
        assert isinstance(exc, BaseApiException)
        assert (exc.code, exc.http_status) == ("INVALID_REQUEST", 400)
        assert exc.issues == []

    def test_carries_field_and_rule_only(self):
        """
        @tc -
        @story US-SEC01-005
        In plain words: the issue names the field and the rule, never the submitted value.
        """
        exc = InvalidRequestException([("name", "too_long"), ("age", "int_parsing")])
        assert exc.issues == [{"field": "name", "rule": "too_long"}, {"field": "age", "rule": "int_parsing"}]

    def test_text_is_the_code_only(self):
        """
        @tc -
        @story US-SEC01-005
        """
        assert str(InvalidRequestException([("a", "b")], hint="Check the fields.")) == "INVALID_REQUEST"
