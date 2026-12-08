"""
@file     apps/admin_api/middleware/test_origin_allow_list_middleware.py
@module   Configuration and delivery
@description
  refuses an  not on the list; refuses an unsafe method without the console header (second defence against cross-site requests).
  In plain words: refuses an  not on the list; refuses an unsafe method without the console header (second defence against cross-site requests). 
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/middleware/test_origin_allow_list_middleware.py
@lld-synced v0.1
@status   built
@story    US-SEC01-021, US-SEC01-015
@subtask  ST-SEC01-021-BE-03
"""
import asyncio

import pytest
from starlette.applications import Starlette
from starlette.responses import PlainTextResponse
from starlette.routing import Route
from starlette.testclient import TestClient

from apps.admin_api.middleware.origin_allow_list_middleware import OriginAllowListMiddleware
from config.security_settings import SecuritySettings

ALLOWED = "https://console.example"
UNSAFE = ["POST", "PUT", "PATCH", "DELETE"]


def _ok(request):
    return PlainTextResponse("ok")


def _client(**overrides) -> TestClient:
    settings = SecuritySettings(**{"cors_allowed_origins": [ALLOWED], **overrides})
    inner = Starlette(routes=[Route("/v1/x", _ok, methods=["GET", "HEAD", "OPTIONS", *UNSAFE])])
    return TestClient(OriginAllowListMiddleware(inner, settings), base_url="https://api.example")


class TestOriginAllowListMiddleware:
    """
    @class TestOriginAllowListMiddleware
    @story US-SEC01-021, US-SEC01-015
    @subtask ST-SEC01-021-BE-03
    In plain words: the tests of the origin and console header checks; one case per branch.
    """

    def test_listed_origin_is_served(self):
        """
        @story US-SEC01-021
        @ac AC-SEC01-021-03
        In plain words: a request from a listed origin goes through.
        """
        assert _client().get("/v1/x", headers={"Origin": ALLOWED}).text == "ok"

    def test_unlisted_origin_is_refused_with_standard_body(self):
        """
        @story US-SEC01-021
        @ac AC-SEC01-021-03
        In plain words: a request from another origin is refused with the standard error body and is not run.
        """
        response = _client().get("/v1/x", headers={"Origin": "https://evil.example"})
        assert response.status_code == 403
        body = response.json()
        assert set(body) == {"error"} and set(body["error"]) == {"code", "message", "fields"}
        assert body["error"]["code"] == "ORIGIN_NOT_ALLOWED" and body["error"]["fields"] == []

    @pytest.mark.parametrize("origin", ["null", ALLOWED + ".evil.example", "http://console.example", ALLOWED + "/"])
    def test_lookalike_origins_are_refused(self, origin):
        """
        @story US-SEC01-021
        @ac AC-SEC01-021-03
        In plain words: "null", a longer host, a different scheme or a trailing slash is not the listed origin.
        """
        assert _client().get("/v1/x", headers={"Origin": origin}).status_code == 403

    def test_empty_list_refuses_every_origin(self):
        """
        @story US-SEC01-021
        @ac AC-SEC01-021-03
        In plain words: with no origin on the list (the closed default), any origin is refused.
        """
        client = _client(cors_allowed_origins=[])
        assert client.get("/v1/x", headers={"Origin": ALLOWED}).status_code == 403

    def test_request_without_origin_is_served(self):
        """
        @story US-SEC01-021
        In plain words: a call from a program (no Origin header, no cookie) is not blocked by the origin rule.
        """
        assert _client().post("/v1/x").text == "ok"

    @pytest.mark.parametrize("method", UNSAFE)
    def test_unsafe_method_with_cookie_and_no_console_header_is_refused(self, method):
        """
        @story US-SEC01-021, US-SEC01-015
        @ac AC-SEC01-021-03
        In plain words: a cookie-carrying change request without the console header is refused.
        """
        response = _client().request(method, "/v1/x", headers={"Cookie": "session=synthetic"})
        assert response.status_code == 403
        assert response.json()["error"]["code"] == "CONSOLE_HEADER_REQUIRED"

    def test_unsafe_method_with_cookie_and_console_header_is_served(self):
        """
        @story US-SEC01-021, US-SEC01-015
        In plain words: the console sends its header, so the change request goes through.
        """
        headers = {"Cookie": "session=synthetic", "X-FDAPI-Console": "1", "Origin": ALLOWED}
        assert _client().post("/v1/x", headers=headers).text == "ok"

    def test_safe_method_with_cookie_needs_no_console_header(self):
        """
        @story US-SEC01-021
        In plain words: a read with a cookie does not need the console header.
        """
        assert _client().get("/v1/x", headers={"Cookie": "session=synthetic"}).text == "ok"

    def test_console_header_name_comes_from_settings(self):
        """
        @story US-SEC01-021
        In plain words: the header name is a setting, not a fixed text.
        """
        client = _client(console_header_name="X-Other")
        assert client.post("/v1/x", headers={"Cookie": "a=b", "X-FDAPI-Console": "1"}).status_code == 403
        assert client.post("/v1/x", headers={"Cookie": "a=b", "X-Other": "1"}).text == "ok"

    def test_non_http_scope_is_passed_on(self):
        """
        @story US-SEC01-021
        In plain words: lifespan events are not touched.
        """
        seen = []

        async def inner(scope, receive, send):
            seen.append(scope["type"])

        asyncio.run(OriginAllowListMiddleware(inner, SecuritySettings())({"type": "lifespan"}, None, None))
        assert seen == ["lifespan"]
