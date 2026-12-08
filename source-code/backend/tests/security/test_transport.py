"""
@file     tests/security/test_transport.py
@module   Configuration and delivery
@description
  plain HTTP is redirected or refused at the entry point of both apps; link settings are secure.
  In plain words: plain HTTP is redirected or refused at the entry point of both apps; link settings are secure.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_transport.py
@lld-synced v0.1
@status   built
@story    US-SEC01-020
@subtask  ST-SEC01-020-BE-04
"""
import pytest
from starlette.applications import Starlette
from starlette.responses import PlainTextResponse
from starlette.routing import Route
from starlette.testclient import TestClient

from apps.admin_api.middleware.transport_guard_middleware import TransportGuardMiddleware as AdminGuard
from apps.recognition_api.middleware.transport_guard_middleware import (
    TransportGuardMiddleware as RecognitionGuard,
)
from config.security_settings import SecuritySettings
from libs.common import TransportGuardService

GUARDS = [AdminGuard, RecognitionGuard]


def _ping(request):
    return PlainTextResponse("served")


def _client(guard, base_url="http://api.example") -> TestClient:
    inner = Starlette(routes=[Route("/v1/ping", _ping, methods=["GET", "POST", "PUT", "DELETE"])])
    settings = SecuritySettings(environment="production")
    return TestClient(guard(inner, settings), base_url=base_url, follow_redirects=False)


class TestTransport:
    """
    @class TestTransport
    @story US-SEC01-020
    @subtask ST-SEC01-020-BE-04
    In plain words: a request over plain HTTP never reaches a route in production.
    """

    @pytest.mark.parametrize("guard", GUARDS)
    def test_plain_http_redirected_or_refused(self, guard):
        """
        @tc TC-SEC01-020-S01
        @story US-SEC01-020
        @ac AC-SEC01-020-01
        In plain words: a plain GET is redirected to HTTPS; a plain POST is refused; neither is served.
        """
        client = _client(guard)
        redirected = client.get("/v1/ping")
        assert redirected.status_code == 308 and redirected.headers["location"].startswith("https://")
        assert "served" not in redirected.text
        refused = client.post("/v1/ping")
        assert refused.status_code == 403 and refused.json()["error"]["code"] == "HTTPS_REQUIRED"

    @pytest.mark.parametrize("guard", GUARDS)
    def test_header_claim_from_unlisted_sender_does_not_open_the_door(self, guard):
        """
        @tc TC-SEC01-020-S01
        @story US-SEC01-020
        @ac AC-SEC01-020-01
        In plain words: a forged "I came over HTTPS" header from a stranger does not help.
        """
        response = _client(guard).delete("/v1/ping", headers={"X-Forwarded-Proto": "https"})
        assert response.status_code == 403

    @pytest.mark.parametrize("guard", GUARDS)
    def test_https_request_is_served(self, guard):
        """
        @tc TC-SEC01-020-S01
        @story US-SEC01-020
        In plain words: the same request over HTTPS is served.
        """
        assert _client(guard, "https://api.example").get("/v1/ping").text == "served"

    def test_link_settings_for_database_cache_and_outside_calls_are_secure(self):
        """
        @tc TC-SEC01-020-S01
        @story US-SEC01-020
        @ac AC-SEC01-020-01
        In plain words: the default settings use TLS for database, cache and outside calls, and weak ones are named.
        """
        guard = TransportGuardService()
        assert guard.link_problems(SecuritySettings()) == []
        assert guard.link_problems(SecuritySettings(redis_tls=False)) == ["cache link does not use TLS"]
