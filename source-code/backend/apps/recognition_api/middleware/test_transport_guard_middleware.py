"""
@file     apps/recognition_api/middleware/test_transport_guard_middleware.py
@module   Configuration and delivery
@description
  Tests of the plain HTTP guard.
  In plain words: in production a plain HTTP request is redirected (GET) or refused (other methods); a secure
  request, or any request outside production, goes through.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/recognition_api/middleware/test_transport_guard_middleware.py
@lld-synced v0.1
@status   built
@story    US-SEC01-020
@subtask  ST-SEC01-020-BE-03
"""
import asyncio

import pytest
from starlette.applications import Starlette
from starlette.responses import PlainTextResponse
from starlette.routing import Route
from starlette.testclient import TestClient

from apps.recognition_api.middleware.transport_guard_middleware import TransportGuardMiddleware
from config.security_settings import SecuritySettings


def _ok(request):
    return PlainTextResponse("ok")


def _client(base_url: str = "http://api.example", **overrides) -> TestClient:
    settings = SecuritySettings(**{"environment": "production", **overrides})
    inner = Starlette(routes=[Route("/v1/ping", _ok, methods=["GET", "POST", "PUT", "DELETE"])])
    return TestClient(TransportGuardMiddleware(inner, settings), base_url=base_url, follow_redirects=False)


class TestTransportGuardMiddleware:
    """
    @class TestTransportGuardMiddleware
    @story US-SEC01-020
    @subtask ST-SEC01-020-BE-03
    In plain words: the tests of the guard; one case per branch.
    """

    def test_plain_get_is_redirected_to_https(self):
        """
        @story US-SEC01-020
        @ac AC-SEC01-020-01
        In plain words: a plain GET gets a redirect to the same address over HTTPS.
        """
        response = _client().get("/v1/ping?a=1")
        assert response.status_code == 308
        assert response.headers["location"] == "https://api.example/v1/ping?a=1"

    @pytest.mark.parametrize("method", ["POST", "PUT", "DELETE"])
    def test_plain_unsafe_method_is_refused_with_standard_body(self, method):
        """
        @story US-SEC01-020
        @ac AC-SEC01-020-01
        In plain words: a plain POST, PUT or DELETE is refused with the standard error body and is not run.
        """
        response = _client().request(method, "/v1/ping")
        assert response.status_code == 403
        body = response.json()
        assert set(body) == {"error"} and set(body["error"]) == {"code", "message", "fields"}
        assert body["error"]["code"] == "HTTPS_REQUIRED" and body["error"]["fields"] == []

    def test_https_request_goes_through(self):
        """
        @story US-SEC01-020
        In plain words: a request over HTTPS is served.
        """
        assert _client("https://api.example").get("/v1/ping").text == "ok"

    def test_forwarded_proto_from_a_trusted_proxy_counts(self):
        """
        @story US-SEC01-020
        In plain words: a listed proxy that says the user came over HTTPS is believed.
        """
        client = _client(trusted_proxies=["testclient"])
        assert client.get("/v1/ping", headers={"X-Forwarded-Proto": "https"}).text == "ok"

    def test_forwarded_proto_from_other_senders_is_ignored(self):
        """
        @story US-SEC01-020
        @ac AC-SEC01-020-01
        In plain words: anyone not on the proxy list cannot claim HTTPS with a header.
        """
        client = _client(trusted_proxies=["10.9.9.9"])
        assert client.post("/v1/ping", headers={"X-Forwarded-Proto": "https"}).status_code == 403
        assert client.get("/v1/ping", headers={"X-Forwarded-Proto": "https"}).status_code == 308

    def test_outside_production_plain_http_is_allowed(self):
        """
        @story US-SEC01-020
        In plain words: on a laptop (development) plain HTTP works.
        """
        assert _client(environment="development").get("/v1/ping").text == "ok"

    def test_odd_host_is_refused_not_redirected(self):
        """
        @story US-SEC01-020
        In plain words: a Host header with odd characters is never copied into a redirect.
        """
        response = _client().get("/v1/ping", headers={"Host": "evil.example/x@y"})
        assert response.status_code == 403
        assert "location" not in response.headers

    def test_non_http_scope_is_passed_on(self):
        """
        @story US-SEC01-020
        In plain words: lifespan events are not touched by the guard.
        """
        seen = []

        async def inner(scope, receive, send):
            seen.append(scope["type"])

        guard = TransportGuardMiddleware(inner, SecuritySettings(environment="production"))
        asyncio.run(guard({"type": "lifespan"}, None, None))
        assert seen == ["lifespan"]
