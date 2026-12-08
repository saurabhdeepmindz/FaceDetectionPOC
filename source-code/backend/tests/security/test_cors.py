"""
@file     tests/security/test_cors.py
@module   Configuration and delivery
@description
  a request from an origin that is not on the allow-list is refused; the list never holds a star.
  In plain words: a request from an origin that is not on the allow-list is refused; the list never holds a star.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_cors.py
@lld-synced v0.1
@status   built
@story    US-SEC01-021
@subtask  ST-SEC01-021-BE-04
"""
import pytest
from starlette.applications import Starlette
from starlette.responses import PlainTextResponse
from starlette.routing import Route
from starlette.testclient import TestClient

from apps.admin_api.middleware.origin_allow_list_middleware import OriginAllowListMiddleware
from config.security_settings import SecuritySettings

ALLOWED = "https://console.example"


def _route(request):
    return PlainTextResponse("served")


def _client() -> TestClient:
    settings = SecuritySettings(cors_allowed_origins=[ALLOWED])
    app = Starlette(routes=[Route("/v1/employees", _route, methods=["GET", "POST"])])
    return TestClient(OriginAllowListMiddleware(app, settings), base_url="https://api.example")


class TestCors:
    """
    @class TestCors
    @story US-SEC01-021
    @subtask ST-SEC01-021-BE-04
    In plain words: only listed origins can use the API from a browser.
    """

    def test_unlisted_origin_refused(self):
        """
        @tc TC-SEC01-021-S03
        @story US-SEC01-021
        @ac AC-SEC01-021-03
        In plain words: a request from an unlisted origin is refused and the route does not run.
        """
        response = _client().get("/v1/employees", headers={"Origin": "https://evil.example"})
        assert response.status_code == 403
        assert "served" not in response.text
        assert response.json()["error"]["code"] == "ORIGIN_NOT_ALLOWED"

    def test_listed_origin_is_served(self):
        """
        @tc TC-SEC01-021-S03
        @story US-SEC01-021
        @ac AC-SEC01-021-03
        In plain words: the console origin on the list is served.
        """
        assert _client().get("/v1/employees", headers={"Origin": ALLOWED}).text == "served"

    def test_cross_site_change_with_cookie_and_no_console_header_is_refused(self):
        """
        @tc TC-SEC01-021-S03
        @story US-SEC01-021, US-SEC01-015
        @ac AC-SEC01-021-03
        In plain words: a forged cross-site POST that rides on a cookie is refused.
        """
        response = _client().post("/v1/employees", headers={"Cookie": "session=synthetic"})
        assert response.status_code == 403

    def test_wildcard_origin_cannot_be_configured(self):
        """
        @tc TC-SEC01-021-S03
        @story US-SEC01-021
        @ac AC-SEC01-021-03
        In plain words: the settings refuse a star in the origin list.
        """
        with pytest.raises(ValueError, match="wildcard"):
            SecuritySettings(cors_allowed_origins=["*"])
