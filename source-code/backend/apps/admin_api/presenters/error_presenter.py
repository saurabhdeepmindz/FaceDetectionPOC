"""
@file     apps/admin_api/presenters/error_presenter.py
@module   Error handling
@description
  Returns the standard failure body as JSON; registered on the app for every error kind.
  In plain words: turns any failure into the standard body and logs one safe line.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/presenters/error_presenter.py
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-04
@contract C-SEC01-01
"""
import logging
import uuid

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.responses import JSONResponse

from apps.admin_api.middleware.request_id_middleware import SAFE_ID, request_id_var
from libs.common import BaseApiException, ErrorBodyService

LOG = logging.getLogger("fdapi.errors")
NO_STORE_PREFIX = "/admin/v1/auth/"
KEPT_HEADERS = ("allow", "www-authenticate", "retry-after", "x-ratelimit-limit", "x-ratelimit-remaining")


class ErrorPresenter:
    """
    @class ErrorPresenter
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-04
    @contract C-SEC01-01
    In plain words: returns the JSON response; `register(app)` is called in `create_app`.
    @dependencies ErrorBodyService.build
    Class RTM: US-SEC01-026 | ST-SEC01-026-BE-04 | C-SEC01-01
    """

    def __init__(self, service: ErrorBodyService | None = None) -> None:
        self._service = service or ErrorBodyService()

    def present(self, request: Request, exc: BaseException) -> JSONResponse:
        """
        @method ErrorPresenter.present
        @story US-SEC01-026
        Builds the standard body for `exc` and returns it with the right status; replies of the paths under `/admin/v1/auth/` also say no-store. Only the error class name
        of an unexpected error is logged, never its text.
        """
        model = self._service.build(exc, self._request_id(request))
        if model.status >= 500:
            LOG.error("request failed: %s", type(exc).__name__, extra={"request_id": model.request_id})
        headers = self._headers(exc) or {}
        if request.url.path.startswith(NO_STORE_PREFIX):
            headers = {**headers, "Cache-Control": "no-store", "Pragma": "no-cache"}  # a sign-in, password or app step reply is never kept by a browser
        return JSONResponse(model.to_dict(), status_code=model.status, headers=headers or None)

    @classmethod
    def register(cls, app: FastAPI) -> "ErrorPresenter":
        """
        Registers the handlers for BaseApiException (through its base `Exception` rule below it),
        request validation, framework HTTP errors (404 and 405 too) and `Exception`.
        """
        presenter = cls()

        async def handle(request: Request, exc: Exception) -> JSONResponse:
            return presenter.present(request, exc)

        for kind in (RequestValidationError, StarletteHTTPException, Exception):
            app.add_exception_handler(kind, handle)
        app.add_exception_handler(BaseApiException, handle)
        return presenter

    @staticmethod
    def _request_id(request: Request) -> str:
        found = getattr(request.state, "request_id", None) or request_id_var.get()
        if found:
            return str(found)
        sent = request.headers.get("x-request-id", "")
        return sent if SAFE_ID.fullmatch(sent) else uuid.uuid4().hex

    @staticmethod
    def _headers(exc: BaseException) -> dict[str, str] | None:
        raw = getattr(exc, "headers", None)  # a framework error or a deliberate refusal such as RATE_LIMITED
        if not isinstance(exc, (StarletteHTTPException, BaseApiException)) or not raw:
            return None
        return {k: v for k, v in raw.items() if k.lower() in KEPT_HEADERS} or None
