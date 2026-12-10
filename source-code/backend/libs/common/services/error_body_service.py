"""
@file     libs/common/services/error_body_service.py
@module   Error handling
@description
  Maps any error to the one standard failure body.
  In plain words: one standard failure body, no stack, query, path or library name; unknown errors become a generic 500.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/error_body_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-03
@contract C-SEC01-01
"""
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from libs.common.errors.base_exception import BaseApiException
from libs.common.errors.invalid_request_exception import InvalidRequestException
from libs.common.models.error_body_model import ErrorBodyModel
from libs.common.services.validation_error_service import ValidationErrorService

# status -> (reason code, fixed message). The framework's own text is never used.
HTTP_REASONS: dict[int, tuple[str, str]] = {
    400: ("BAD_REQUEST", "The request could not be understood."),
    401: ("UNAUTHORIZED", "Authentication is required."),
    403: ("FORBIDDEN", "You are not allowed to do this."),
    404: ("NOT_FOUND", "The resource was not found."),
    405: ("METHOD_NOT_ALLOWED", "This method is not allowed here."),
    409: ("CONFLICT", "The request conflicts with the current state."),
    413: ("PAYLOAD_TOO_LARGE", "The request is too large."),
    415: ("UNSUPPORTED_MEDIA_TYPE", "This content type is not supported."),
    422: ("VALIDATION_ERROR", "The request is not valid."),
    429: ("TOO_MANY_REQUESTS", "Too many requests. Try again later."),
    503: ("SERVICE_UNAVAILABLE", "The service is temporarily unavailable. Try again later."),
}
GENERIC_CLIENT = ("REQUEST_REJECTED", "The request was rejected.")
GENERIC_SERVER = ("INTERNAL_ERROR", "The service could not complete the request.")
VALIDATION_HINT = "Check the request and try again."


class ErrorBodyService:
    """
    @class ErrorBodyService
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-03
    @contract C-SEC01-01
    @owasp A05 AC-SEC-PLT-28
    In plain words: turns an error into the standard body; the error's own text, class and trace are never copied.
    @dependencies ErrorBodyModel, BaseApiException
    Class RTM: US-SEC01-026 | ST-SEC01-026-BE-03 | C-SEC01-01 | A05 AC-SEC-PLT-28
    """

    def build(self, exc: BaseException, request_id: str) -> ErrorBodyModel:
        """
        @method ErrorBodyService.build
        @story US-SEC01-026
        A deliberate error gives its own code, status, fixed message and hint; a validation error gives 400 INVALID_REQUEST
        with the field and rule names, without echoing input; a framework HTTP error gives its status with a fixed text; anything else
        gives a generic 500.
        """
        if isinstance(exc, BaseApiException):
            issues = getattr(exc, "issues", None) or []
            fields = tuple((i["field"], i["rule"]) for i in issues)
            return ErrorBodyModel(exc.http_status, request_id, exc.code, exc.message, exc.hint, fields, getattr(exc, "details", None))
        if isinstance(exc, RequestValidationError):
            fields = tuple(ValidationErrorService().issues(exc.errors()))
            invalid = InvalidRequestException
            return ErrorBodyModel(invalid.http_status, request_id, invalid.code, invalid.message, VALIDATION_HINT, fields)
        if isinstance(exc, StarletteHTTPException):
            return self._http(exc.status_code, request_id)
        return self._http(500, request_id)

    @staticmethod
    def _http(status: int, request_id: str) -> ErrorBodyModel:
        generic = GENERIC_CLIENT if 400 <= status < 500 else GENERIC_SERVER
        code, message = HTTP_REASONS.get(status, generic)
        return ErrorBodyModel(status if status >= 400 else 500, request_id, code, message)
