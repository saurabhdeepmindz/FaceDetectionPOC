"""
@file     libs/common/models/test_error_body_model.py
@module   Error handling
@description
  Tests of the standard failure body and its service.
  In plain words: every failure becomes {request_id, outcome, data, error:{code,message,hint}} and nothing inside leaks.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/test_error_body_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-03
@contract C-SEC01-01
"""
import pytest
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException

from libs.common.errors.conflict_exception import ConflictException
from libs.common.errors.unauthorized_exception import UnauthorizedException
from libs.common.services.error_body_service import ErrorBodyService

RID = "req-0000-1234"
LEAK = "SELECT password FROM users at C:\\app\\x.py via sqlalchemy"


class TestErrorBodyModel:
    """
    @class TestErrorBodyModel
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-03
    @owasp A05 AC-SEC-PLT-28
    In plain words: the shape of the failure body and what each kind of error is turned into.
    """

    def test_tc_sec01_026_s01(self):
        """
        @tc TC-SEC01-026-S01
        @story US-SEC01-026
        @ac AC-SEC01-026-01
        In plain words: an unknown error with inner detail gives a generic 500 body with no detail in it.
        """
        model = ErrorBodyService().build(RuntimeError(LEAK), RID)
        body = model.to_dict()
        assert model.status == 500 and body["outcome"] == "error" and body["data"] is None
        assert body["request_id"] == RID
        assert set(body["error"]) == {"code", "message", "hint"} and body["error"]["code"] == "INTERNAL_ERROR"
        assert "SELECT" not in str(body) and "sqlalchemy" not in str(body) and "x.py" not in str(body)

    def test_shape_is_exactly_the_standard_one(self):
        """
        @story US-SEC01-026
        In plain words: top level keys are request_id, outcome, data, error and nothing else.
        """
        body = ErrorBodyService().build(ConflictException("Pick another name."), RID).to_dict()
        assert list(body) == ["request_id", "outcome", "data", "error"]
        assert body["error"] == {"code": "CONFLICT", "message": ConflictException.message, "hint": "Pick another name."}

    def test_deliberate_exception_uses_its_own_status_and_never_the_reason(self):
        """
        @story US-SEC01-026
        In plain words: a 401 keeps its fixed message; the private reason does not reach the body.
        """
        model = ErrorBodyService().build(UnauthorizedException(reason="key abc expired at /app/k.py"), RID)
        assert model.status == 401 and "abc" not in str(model.to_dict()) and "/app" not in str(model.to_dict())

    @pytest.mark.parametrize(("status", "code"), [(404, "NOT_FOUND"), (405, "METHOD_NOT_ALLOWED"),
                                                  (429, "TOO_MANY_REQUESTS"), (418, "REQUEST_REJECTED")])
    def test_framework_http_errors(self, status, code):
        """
        @story US-SEC01-026
        In plain words: the framework 404 and 405 (and others) get the standard body; its own text is dropped.
        """
        model = ErrorBodyService().build(HTTPException(status, detail="Not Found: starlette detail"), RID)
        assert (model.status, model.to_dict()["error"]["code"]) == (status, code)
        assert "starlette" not in str(model.to_dict())

    def test_validation_error_does_not_echo_input(self):
        """
        @story US-SEC01-026
        In plain words: a body check failure is 400 INVALID_REQUEST with a fixed message and the field and rule names; the sent value is not echoed.
        """
        exc = RequestValidationError([{"loc": ("body", "count"), "msg": "bad", "input": "probe_value_5821", "type": "x"}])
        model = ErrorBodyService().build(exc, RID)
        assert model.status == 400 and model.to_dict()["error"]["code"] == "INVALID_REQUEST"
        assert model.to_dict()["error"]["fields"] == [{"field": "count", "rule": "x"}]
        assert "probe_value_5821" not in str(model.to_dict())
