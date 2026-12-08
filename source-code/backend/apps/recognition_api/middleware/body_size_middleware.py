"""
@file     apps/recognition_api/middleware/body_size_middleware.py
@module   Input handling
@description
  Refuses a request body above the cap of the device API (an image of the size cap sent as text, plus a small frame) with 413.
  In plain words: answers 413 over the cap.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/middleware/body_size_middleware.py
@lld-synced v0.1
@status   built
@story    US-SEC01-011
@subtask  ST-SEC01-011-BE-02
@owasp   A04 AC-SEC-PLT-21
"""
import json

from apps.recognition_api.middleware.request_id_middleware import request_id_var
from config.security_settings import SecuritySettings
from libs.common import ErrorBodyService, InvalidRequestException, PayloadTooLargeException

MEBIBYTE = 1024 * 1024
FRAME_ALLOWANCE = 64 * 1024  # JSON frame, field names, a few small fields


def body_cap_bytes(settings: SecuritySettings) -> int:
    """Largest body of the device API: the image cap as base64 text (4/3 of the bytes) plus a small frame."""
    return settings.max_image_megabytes * MEBIBYTE * 4 // 3 + FRAME_ALLOWANCE


class BodySizeMiddleware:
    """
    @class BodySizeMiddleware
    @story US-SEC01-011
    @subtask ST-SEC01-011-BE-02
    @owasp A04 AC-SEC-PLT-21
    In plain words: answers 413 over the cap, using the standard error body.
    @dependencies SecuritySettings, ErrorBodyService
    Class RTM: US-SEC01-011 | ST-SEC01-011-BE-02 | no contract | A04 AC-SEC-PLT-21
    """

    def __init__(self, app, settings: SecuritySettings | None = None) -> None:
        self.app = app
        self.settings = settings if settings is not None else SecuritySettings.from_environment()
        self.cap = body_cap_bytes(self.settings)
        self._errors = ErrorBodyService()

    async def __call__(self, scope, receive, send) -> None:
        """
        @method BodySizeMiddleware.__call__
        @story US-SEC01-011
        A declared length above the cap is refused (413) before the body is read; a missing or bad length
        header is counted as the body streams in; the count stops the request at the cap. The answer is
        the standard error body. Outside HTTP the call goes on unchanged.
        """
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        refusal = self._check_declared(scope)
        if refusal is not None:
            await self._refuse(send, refusal)
            return
        state = {"started": False, "seen": 0}

        async def counting_receive():
            message = await receive()
            if message["type"] == "http.request":
                state["seen"] += len(message.get("body", b""))
                if state["seen"] > self.cap:
                    raise PayloadTooLargeException()
            return message

        async def tracking_send(message):
            if message["type"] == "http.response.start":
                state["started"] = True
            await send(message)

        try:
            await self.app(scope, counting_receive, tracking_send)
        except PayloadTooLargeException as exc:
            if state["started"]:
                raise
            await self._refuse(send, exc)

    def _check_declared(self, scope) -> PayloadTooLargeException | InvalidRequestException | None:
        for name, value in scope.get("headers", []):
            if name.lower() == b"content-length":
                if not value.isdigit():
                    return InvalidRequestException([("Content-Length", "format")])
                return PayloadTooLargeException() if int(value) > self.cap else None
        return None

    async def _refuse(self, send, exc) -> None:
        body = json.dumps(self._errors.build(exc, request_id_var.get() or "-").to_dict()).encode("utf-8")
        headers = [(b"content-type", b"application/json"), (b"content-length", str(len(body)).encode("ascii"))]
        await send({"type": "http.response.start", "status": exc.http_status, "headers": headers})
        await send({"type": "http.response.body", "body": body})
