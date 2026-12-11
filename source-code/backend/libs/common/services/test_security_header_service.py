"""
@file     libs/common/services/test_security_header_service.py
@module   Configuration and delivery
@description
  Tests of the header set and the no-store rule.
  In plain words: every response gets the project header set; every route except health says do not store.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/services/test_security_header_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-021
@subtask  ST-SEC01-021-BE-01
"""
import pytest

from libs.common.policies.no_store_policy import NoStorePolicy
from libs.common.services.security_header_service import SecurityHeaderService

SENSITIVE_ROUTES = ["/admin/v1/auth/sign-in", "/v1/employees", "/admin/v1/keys", "/admin/v1/kpis/series.csv",
                    "/v1/verify", "/", "/healthy-sounding-route"]
HEALTH_ROUTES = ["/health", "/health/live", "/health/ready", "/health/ready?x=1", "/health/"]
API_SET = {
    "Content-Security-Policy": "default-src 'none'; frame-ancestors 'none'; base-uri 'none'",
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "no-referrer",
    "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
    "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
}


class TestSecurityHeaderService:
    """
    @class TestSecurityHeaderService
    @story US-SEC01-021
    @subtask ST-SEC01-021-BE-01
    In plain words: the tests of the header set and no-store rule.
    """

    def test_api_set_has_the_agreed_values(self):
        """
        @story US-SEC01-021
        @ac AC-SEC01-021-02
        In plain words: the API set is exactly the table of the LLD (section 6.5), plus no-store.
        """
        headers = SecurityHeaderService().headers_for("api")
        assert headers == {**API_SET, "Cache-Control": "no-store"}

    def test_console_set_uses_the_nonce_form_of_the_policy(self):
        """
        @story US-SEC01-021
        In plain words: the console set differs in the content policy and the referrer policy; the nonce is placed.
        """
        headers = SecurityHeaderService().headers_for("console", nonce="abc123XYZ")
        assert "script-src 'self' 'nonce-abc123XYZ'" in headers["Content-Security-Policy"]
        assert "frame-ancestors 'none'" in headers["Content-Security-Policy"]
        assert headers["Referrer-Policy"] == "strict-origin-when-cross-origin"
        assert headers["X-Frame-Options"] == "DENY"

    @pytest.mark.parametrize("nonce", [None, "", "a'b", "x; script-src *", "n\r\nX: y"])
    def test_console_set_refuses_missing_or_unsafe_nonce(self, nonce):
        """
        @story US-SEC01-021
        In plain words: a nonce that could break out of the policy text is refused.
        """
        with pytest.raises(ValueError):
            SecurityHeaderService().headers_for("console", nonce=nonce)

    def test_unknown_kind_is_refused(self):
        """
        @story US-SEC01-021
        In plain words: no guessing; an unknown kind raises.
        """
        with pytest.raises(ValueError):
            SecurityHeaderService().headers_for("other")

    @pytest.mark.parametrize("path", HEALTH_ROUTES)
    def test_health_routes_are_not_no_store(self, path):
        """
        @story US-SEC01-021
        In plain words: the health routes may be cached; the rest of the set is still present.
        """
        headers = SecurityHeaderService().headers_for("api", path=path)
        assert "Cache-Control" not in headers
        assert headers["X-Content-Type-Options"] == "nosniff"

    @pytest.mark.security
    @pytest.mark.parametrize("path", SENSITIVE_ROUTES)
    def test_tc_sec01_021_s01_no_store_on_every_route_except_health(self, path):
        """
        @tc TC-SEC01-021-S01
        @story US-SEC01-021
        @ac AC-SEC01-021-01
        In plain words: sign-in, personal data, keys and exports tell browsers and proxies not to store the reply.
        """
        assert NoStorePolicy().applies(path) is True
        assert SecurityHeaderService().headers_for("api", path=path)["Cache-Control"] == "no-store"

    @pytest.mark.security
    @pytest.mark.parametrize("path", [None, "/v1/verify", "/admin/v1/auth/sign-in", "/health/live"])
    def test_tc_sec01_021_s02_header_set_on_every_response(self, path):
        """
        @tc TC-SEC01-021-S02
        @story US-SEC01-021
        @ac AC-SEC01-021-02
        In plain words: whatever the route, the content policy, no content-type guessing, frame protection,
        referrer policy and transport policy are all present.
        """
        headers = SecurityHeaderService().headers_for("api", path=path)
        for name, value in API_SET.items():
            assert headers[name] == value

    @pytest.mark.parametrize("path", ["/docs", "/redoc"])
    def test_the_api_pages_may_load_their_viewer_from_the_cdn(self, path):
        """
        @story US-SEC01-021
        In plain words: /docs and /redoc may load the viewer script from the one CDN, still no frames, and everything else keeps the strict policy.
        """
        policy = SecurityHeaderService().headers_for("api", path=path)["Content-Security-Policy"]
        assert "script-src 'self' https://cdn.jsdelivr.net" in policy
        assert "frame-ancestors 'none'" in policy and "default-src 'none'" in policy
        assert "*" not in policy

    @pytest.mark.parametrize("path", ["/", "/docs/x", "/v1/docs", "/openapi.json", "/admin/v1/auth/sign-in"])
    def test_other_routes_keep_the_strict_policy(self, path):
        """
        @story US-SEC01-021
        In plain words: only the two viewer pages are widened; any other path, even a similar one, keeps the strict policy.
        """
        assert SecurityHeaderService().headers_for("api", path=path)["Content-Security-Policy"] == API_SET["Content-Security-Policy"]
