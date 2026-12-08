"""
@file     apps/admin_api/middleware/origin_allow_list_middleware.py
@module   Configuration and delivery
@description
  refuses an  not on the list; refuses an unsafe method without the console header (second defence against cross-site requests).
  In plain words: refuses an  not on the list; refuses an unsafe method without the console header (second defence against cross-site requests). 
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/middleware/origin_allow_list_middleware.py
@lld-synced v0.1
@status   built
@story    US-SEC01-021, US-SEC01-015
@subtask  ST-SEC01-021-BE-03
"""
import json

from config.security_settings import SecuritySettings

UNSAFE_METHODS = ("POST", "PUT", "PATCH", "DELETE")


def _refusal(code: str, message: str) -> tuple[int, bytes]:
    body = {"error": {"code": code, "message": message, "fields": []}}
    return 403, json.dumps(body).encode("ascii")


class OriginAllowListMiddleware:
    """
    @class OriginAllowListMiddleware
    @story US-SEC01-021, US-SEC01-015
    @subtask ST-SEC01-021-BE-03
    @owasp A05 AC-SEC-PLT-26
    In plain words: refuses an Origin not on the list; refuses an unsafe method that carries a cookie but no
    console header (second defence against cross-site requests).
    @dependencies SecuritySettings
    Class RTM: US-SEC01-021, US-SEC01-015 | ST-SEC01-021-BE-03 | no contract | A05 AC-SEC-PLT-26
    """

    def __init__(self, app, settings: SecuritySettings | None = None) -> None:
        self.app = app
        self.settings = settings if settings is not None else SecuritySettings.from_environment()

    async def __call__(self, scope, receive, send) -> None:
        """
        @method OriginAllowListMiddleware.__call__
        @story US-SEC01-021, US-SEC01-015
        Step 1: an `Origin` that is not an exact entry of the list is refused (403); an unsafe method with a
        cookie and no console header is refused (403). Everything else goes on.
        """
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        headers = {k.lower(): v.decode("latin-1") for k, v in scope.get("headers", [])}
        refusal = self._check(scope["method"], headers)
        if refusal is None:
            await self.app(scope, receive, send)
            return
        status, body = refusal
        out = [(b"content-type", b"application/json"), (b"content-length", str(len(body)).encode("ascii"))]
        await send({"type": "http.response.start", "status": status, "headers": out})
        await send({"type": "http.response.body", "body": body})

    def _check(self, method: str, headers: dict[bytes, str]) -> tuple[int, bytes] | None:
        origin = headers.get(b"origin")
        if origin is not None and origin not in self.settings.cors_allowed_origins:
            return _refusal("ORIGIN_NOT_ALLOWED", "This origin is not allowed.")
        console_header = self.settings.console_header_name.lower().encode("ascii")
        if method in UNSAFE_METHODS and b"cookie" in headers and console_header not in headers:
            return _refusal("CONSOLE_HEADER_REQUIRED", "A required header is missing.")
        return None
