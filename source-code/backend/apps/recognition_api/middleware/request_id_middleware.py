"""
@file     apps/recognition_api/middleware/request_id_middleware.py
@module   Error handling
@description
  Sets the request id (context and X-Request-Id); one file in each app.
  In plain words: gives every request an id, keeps a safe id the caller sent or makes a new one, makes it
  available to the log and the error body, and returns it in the X-Request-Id header.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/middleware/request_id_middleware.py
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-01
"""
import re
import uuid
from contextvars import ContextVar

HEADER = b"x-request-id"
SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{7,63}$")

request_id_var: ContextVar[str | None] = ContextVar("request_id", default=None)


class RequestIdMiddleware:
    """
    @class RequestIdMiddleware
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-01
    In plain words: sets the request id (context and X-Request-Id); one file in each app.
    @dependencies none
    Class RTM: US-SEC01-026 | ST-SEC01-026-BE-01 | no contract
    """

    def __init__(self, app) -> None:
        self.app = app

    async def __call__(self, scope, receive, send) -> None:
        """
        @method RequestIdMiddleware.__call__
        @story US-SEC01-026
        Keeps an incoming id only when it is a short safe token, else makes a new one; stores it in the
        context and in scope["state"], and puts it in the X-Request-Id header of the reply.
        """
        if scope["type"] not in ("http", "websocket"):
            await self.app(scope, receive, send)
            return
        request_id = self._accept(scope.get("headers", []))
        scope.setdefault("state", {})["request_id"] = request_id
        token = request_id_var.set(request_id)

        async def send_with_id(message) -> None:
            if message["type"] == "http.response.start":
                headers = [h for h in message.get("headers", []) if h[0].lower() != HEADER]
                headers.append((HEADER, request_id.encode("ascii")))
                message = {**message, "headers": headers}
            await send(message)

        try:
            await self.app(scope, receive, send_with_id)
        finally:
            request_id_var.reset(token)

    @staticmethod
    def _accept(headers) -> str:
        for name, value in headers:
            if name.lower() == HEADER:
                text = value.decode("latin-1")
                if SAFE_ID.fullmatch(text):
                    return text
                break
        return uuid.uuid4().hex
