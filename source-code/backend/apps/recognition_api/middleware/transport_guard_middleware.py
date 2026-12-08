"""
@file     apps/recognition_api/middleware/transport_guard_middleware.py
@module   Configuration and delivery
@description
  Refuses or redirects plain HTTP in production; one file in each app.
  In plain words: in production a plain HTTP request is redirected (GET) or refused (other methods) before any
  route runs. The HTTPS claim of a proxy header is believed only from the listed proxies.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/middleware/transport_guard_middleware.py
@lld-synced v0.1
@status   built
@story    US-SEC01-020
@subtask  ST-SEC01-020-BE-03
"""
import json

from config.security_settings import SecuritySettings
from libs.common import TransportGuardService

REDIRECT_METHODS = ("GET", "HEAD")
REFUSAL_BODY = {
    "error": {"code": "HTTPS_REQUIRED", "message": "This service accepts secure connections only.", "fields": []}
}


class TransportGuardMiddleware:
    """
    @class TransportGuardMiddleware
    @story US-SEC01-020
    @subtask ST-SEC01-020-BE-03
    In plain words: refuses or redirects plain HTTP in production; one file in each app.
    @dependencies SecuritySettings, TransportGuardService
    Class RTM: US-SEC01-020 | ST-SEC01-020-BE-03 | no contract
    """

    def __init__(self, app, settings: SecuritySettings | None = None) -> None:
        self.app = app
        self.settings = settings if settings is not None else SecuritySettings.from_environment()
        self.guard = TransportGuardService()

    async def __call__(self, scope, receive, send) -> None:
        """
        @method TransportGuardMiddleware.__call__
        @story US-SEC01-020
        In production: a secure request goes on; a plain GET or HEAD is redirected (308) to HTTPS on the same
        host; any other plain request is refused (403, standard error body). Outside production: no change.
        """
        if scope["type"] != "http" or self.settings.environment != "production" or self.guard.is_secure(scope, self.settings.trusted_proxies):
            await self.app(scope, receive, send)
            return
        target = self._https_target(scope) if scope["method"] in REDIRECT_METHODS else None
        if target is None:
            await self._send(send, 403, [], json.dumps(REFUSAL_BODY).encode("ascii"))
        else:
            await self._send(send, 308, [(b"location", target.encode("ascii"))], b"")

    def _https_target(self, scope) -> str | None:
        """The HTTPS address of the same request (built by the service), or None when the host is not plain."""
        host = self._header(scope, b"host") or ""
        if not self.guard.is_safe_host(host):
            return None
        path = scope.get("raw_path", scope["path"].encode("utf-8")).decode("ascii", "ignore") or "/"
        query = scope.get("query_string", b"").decode("ascii", "ignore")
        return self.guard.redirect_target(f"http://{host}{path}" + (f"?{query}" if query else ""))

    @staticmethod
    def _header(scope, name: bytes) -> str | None:
        for key, value in scope.get("headers", []):
            if key.lower() == name:
                return value.decode("latin-1")
        return None

    @staticmethod
    async def _send(send, status: int, headers: list, body: bytes) -> None:
        headers = headers + [(b"content-length", str(len(body)).encode("ascii"))]
        if body:
            headers.append((b"content-type", b"application/json"))
        await send({"type": "http.response.start", "status": status, "headers": headers})
        await send({"type": "http.response.body", "body": body})
