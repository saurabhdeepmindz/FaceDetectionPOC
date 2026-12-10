"""
@file     libs/common/models/test_error_body_details.py
@module   Platform runtime
@description
  Tests of the optional `details` of the standard failure body (R106).
  In plain words: a refusal may carry fixed facts such as the head-turn challenge; a body without them is unchanged.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@pseudo-source none (R106)
@lld-synced v0.1
@status   built
@story    US-API03-018
@subtask  ST-API03-018-BE-13
"""
from libs.common import BaseApiException, ErrorBodyService
from libs.common.models.error_body_model import ErrorBodyModel


class WithDetails(BaseApiException):
    code, http_status, message = "SOME_CODE", 422, "A fixed message."
    details = {"challenge_token": "t" * 20, "direction": "turn_left"}


class TestErrorBodyDetails:
    def test_details_are_in_the_error_object_when_the_refusal_has_them(self):
        """@tc TC-API03-018-P25"""
        body = ErrorBodyService().build(WithDetails("hint"), "req-1").to_dict()
        assert body["error"]["details"] == {"challenge_token": "t" * 20, "direction": "turn_left"} and body["error"]["code"] == "SOME_CODE"

    def test_a_body_without_details_has_no_details_key(self):
        """@tc TC-API03-018-P26"""
        assert "details" not in ErrorBodyModel(422, "r", "C", "m").to_dict()["error"]
        assert "details" not in ErrorBodyService().build(BaseApiException(), "req-1").to_dict()["error"]

    def test_the_details_are_copied_so_the_model_cannot_change_the_exception(self):
        """@tc TC-API03-018-S28"""
        exc = WithDetails()
        ErrorBodyService().build(exc, "r").to_dict()["error"]["details"]["direction"] = "x"
        assert exc.details["direction"] == "turn_left"
