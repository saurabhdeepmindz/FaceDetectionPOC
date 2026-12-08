"""
@file     apps/recognition_api/middleware/security_headers_middleware.py
@module   Configuration and delivery
@description
  Adds the project header set and `Cache-Control: no-store`; one file in each app.
  In plain words: stamps every reply with the security headers, whatever the route or status.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/middleware/security_headers_middleware.py
@lld-synced v0.1
@status   built
@story    US-SEC01-021
@subtask  ST-SEC01-021-BE-02
"""
from libs.common import SecurityHeaderService


class SecurityHeadersMiddleware:
    """
    @class SecurityHeadersMiddleware
    @story US-SEC01-021
    @subtask ST-SEC01-021-BE-02
    In plain words: adds the set and `Cache-Control: no-store` to every reply; one file in each app.
    @dependencies SecurityHeaderService
    Class RTM: US-SEC01-021 | ST-SEC01-021-BE-02 | no contract
    """

    def __init__(self, app, service: SecurityHeaderService | None = None) -> None:
        self.app = app
        self.service = service or SecurityHeaderService()

    async def __call__(self, scope, receive, send) -> None:
        """
        @method SecurityHeadersMiddleware.__call__
        @story US-SEC01-021
        Wraps `send`: on the response start, the project set replaces any same-named header the route set.
        """
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        added = self.service.headers_for("api", path=scope.get("path", "/"))
        names = {name.lower().encode("ascii") for name in added}

        async def send_with_headers(message) -> None:
            if message["type"] == "http.response.start":
                kept = [(k, v) for k, v in message.get("headers", []) if k.lower() not in names]
                kept += [(k.lower().encode("ascii"), v.encode("ascii")) for k, v in added.items()]
                message = {**message, "headers": kept}
            await send(message)

        await self.app(scope, receive, send_with_headers)
