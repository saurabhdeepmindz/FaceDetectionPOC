"""
@file     tests/security/test_headers.py
@module   Configuration and delivery
@description
  every reply carries the project header set, and sensitive replies are marked no-store.
  In plain words: every reply carries the project header set, and sensitive replies are marked no-store.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_headers.py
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

from apps.admin_api.middleware.security_headers_middleware import SecurityHeadersMiddleware as AdminHeaders
from apps.recognition_api.middleware.security_headers_middleware import (
    SecurityHeadersMiddleware as RecognitionHeaders,
)

SENSITIVE = ["/v1/auth/sign-in", "/v1/employees", "/v1/api-keys", "/v1/exports/usage"]
SAMPLE = [*SENSITIVE, "/v1/ping", "/health", "/health/ready"]
REQUIRED = {
    "content-security-policy": "frame-ancestors 'none'",
    "x-content-type-options": "nosniff",
    "x-frame-options": "DENY",
    "referrer-policy": "no-referrer",
    "strict-transport-security": "max-age=",
}


def _body(request):
    # a route that tries to weaken the headers itself
    return PlainTextResponse("data", headers={"Cache-Control": "public, max-age=600", "X-Frame-Options": "SAMEORIGIN"})


def _client(wrapper) -> TestClient:
    routes = [Route(path, _body, methods=["GET"]) for path in SAMPLE]
    return TestClient(wrapper(Starlette(routes=routes)))


WRAPPERS = [AdminHeaders, RecognitionHeaders]


class TestHeaders:
    """
    @class TestHeaders
    @story US-SEC01-021
    @subtask ST-SEC01-021-BE-04
    In plain words: the header set and no-store are on the replies of both apps, whatever the route sets.
    """

    @pytest.mark.parametrize("wrapper", WRAPPERS)
    @pytest.mark.parametrize("path", SENSITIVE)
    def test_no_store_on_sensitive_routes(self, wrapper, path):
        """
        @tc TC-SEC01-021-S01
        @story US-SEC01-021
        @ac AC-SEC01-021-01
        In plain words: sign-in, personal data, keys and exports are marked no-store, even if the route said otherwise.
        """
        assert _client(wrapper).get(path).headers["cache-control"] == "no-store"

    @pytest.mark.parametrize("wrapper", WRAPPERS)
    def test_health_routes_are_not_forced_to_no_store(self, wrapper):
        """
        @tc TC-SEC01-021-S01
        @story US-SEC01-021
        @ac AC-SEC01-021-01
        In plain words: only the health routes are left alone (the policy names them as the one exception).
        """
        assert _client(wrapper).get("/health").headers["cache-control"] != "no-store"

    @pytest.mark.parametrize("wrapper", WRAPPERS)
    @pytest.mark.parametrize("path", SAMPLE)
    def test_header_set_on_sample_of_routes(self, wrapper, path):
        """
        @tc TC-SEC01-021-S02
        @story US-SEC01-021
        @ac AC-SEC01-021-02
        In plain words: every sampled reply has the content policy, nosniff, frame, referrer and transport headers.
        """
        headers = _client(wrapper).get(path).headers
        for name, expected in REQUIRED.items():
            assert expected in headers[name]
        assert headers["x-frame-options"] == "DENY"
