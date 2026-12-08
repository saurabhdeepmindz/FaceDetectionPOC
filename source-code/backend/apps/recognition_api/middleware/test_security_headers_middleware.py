"""
@file     apps/recognition_api/middleware/test_security_headers_middleware.py
@module   Configuration and delivery
@description
  Tests of the security headers middleware.
  In plain words: every reply, success or refusal, carries the project header set; the health routes skip no-store.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/middleware/test_security_headers_middleware.py
@lld-synced v0.1
@status   built
@story    US-SEC01-021
@subtask  ST-SEC01-021-BE-02
"""
import asyncio

import pytest
from starlette.applications import Starlette
from starlette.responses import PlainTextResponse
from starlette.routing import Route
from starlette.testclient import TestClient

from apps.recognition_api.middleware.security_headers_middleware import SecurityHeadersMiddleware
from libs.common import SecurityHeaderService

EXPECTED = SecurityHeaderService().headers_for("api")


def _reply(status: int):
    async def handler(request):
        return PlainTextResponse("x", status_code=status, headers={"Server-Timing": "a", "Referrer-Policy": "unsafe-url"})
    return handler


async def _late(request):
    await asyncio.sleep(0.05)
    return PlainTextResponse("late")


def _client() -> TestClient:
    routes = [Route(f"/s/{code}", _reply(code)) for code in (200, 401, 403, 500)]
    routes += [Route("/late", _late), Route("/health/live", _reply(200))]
    return TestClient(SecurityHeadersMiddleware(Starlette(routes=routes)))


class TestSecurityHeadersMiddleware:
    """
    @class TestSecurityHeadersMiddleware
    @story US-SEC01-021
    @subtask ST-SEC01-021-BE-02
    In plain words: the tests of the middleware; one case per branch of the reply.
    """

    @pytest.mark.parametrize("code", [200, 401, 403, 500])
    def test_header_set_is_on_success_and_refusals(self, code):
        """
        @story US-SEC01-021
        @ac AC-SEC01-021-02
        In plain words: a 200, 401, 403 or 500 reply all carry the full set and no-store.
        """
        response = _client().get(f"/s/{code}")
        assert response.status_code == code
        for name, value in EXPECTED.items():
            assert response.headers[name] == value

    def test_late_reply_still_gets_the_set(self):
        """
        @story US-SEC01-021
        In plain words: a slow handler does not skip the headers.
        """
        assert _client().get("/late").headers["Cache-Control"] == "no-store"

    def test_handler_header_cannot_weaken_the_set(self):
        """
        @story US-SEC01-021
        @ac AC-SEC01-021-02
        In plain words: a route that sets a weaker Referrer-Policy is overwritten; its other headers stay.
        """
        response = _client().get("/s/200")
        assert response.headers.get_list("referrer-policy") == ["no-referrer"]
        assert response.headers["server-timing"] == "a"

    def test_health_reply_has_set_but_no_no_store(self):
        """
        @story US-SEC01-021
        @ac AC-SEC01-021-01
        In plain words: health keeps the set but may be cached.
        """
        response = _client().get("/health/live")
        assert "cache-control" not in response.headers
        assert response.headers["x-frame-options"] == "DENY"

    def test_non_http_scope_is_passed_on(self):
        """
        @story US-SEC01-021
        In plain words: lifespan events are not touched.
        """
        seen = []

        async def inner(scope, receive, send):
            seen.append(scope["type"])

        asyncio.run(SecurityHeadersMiddleware(inner)({"type": "lifespan"}, None, None))
        assert seen == ["lifespan"]
