"""
@file     apps/recognition_api/middleware/rate_limit_headers_middleware.py
@module   Device API: rate limit
@description
  Puts the rate-limit headers on error answers too.
  In plain words: the rate limiter notes the limit and what is left for the calling key; an answer that was built from an error (for example a 400 for a bad image) would lose those headers, so this adds them back when the answer has none. An answer that already has them is not changed.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API05-001
@subtask  ST-API05-001-BE-20
@owasp    A04
"""
from collections.abc import Mapping

STATE_NAME = "rate_limit_headers"


class RateLimitHeadersMiddleware:
    """
    @class RateLimitHeadersMiddleware
    @story US-API05-001
    @subtask ST-API05-001-BE-20
    In plain words: reads the two header values the rate limit guard left in the request state; with none left (no key, or a refusal before counting) it adds nothing.
    @dependencies none
    Class RTM: US-API05-001 | ST-API05-001-BE-20 | C-API05-01 | A04
    """

    def __init__(self, app) -> None:
        self.app = app

    async def __call__(self, scope, receive, send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        async def send_with(message) -> None:
            if message["type"] == "http.response.start":
                noted = scope.get("state", {}).get(STATE_NAME) if isinstance(scope.get("state"), Mapping) else None
                if noted:
                    have = {name.lower() for name, _ in message.get("headers", [])}
                    extra = [(k.lower().encode("latin-1"), str(v).encode("latin-1")) for k, v in noted.items() if k.lower().encode("latin-1") not in have]
                    if extra:
                        message = {**message, "headers": [*message.get("headers", []), *extra]}
            await send(message)

        await self.app(scope, receive, send_with)
