"""
@file     libs/access/policies/test_public_route_policy.py
@module   Access control
@description
  unit tests of PublicRoutePolicy.
  In plain words: unit tests of PublicRoutePolicy.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/policies/test_public_route_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-02
"""

import pytest

from libs.access.policies.public_route_policy import PublicRoutePolicy

PUBLIC = [
    ("GET", "/health/live"),
    ("GET", "/health/ready"),
    ("POST", "/admin/v1/auth/login"),
    ("POST", "/admin/v1/auth/set-password"),
    ("POST", "/admin/v1/auth/reset-requests"),
    ("POST", "/admin/v1/auth/mfa"),
    ("POST", "/admin/v1/auth/links/check"),
]


class TestPublicRoutePolicy:
    """
    @class TestPublicRoutePolicy
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-02
    In plain words: the tests of the written public route list (six routes, DR-04).
    """

    @pytest.mark.parametrize(("method", "path"), PUBLIC)
    def test_listed_route_is_public(self, method, path):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: each of the six written routes is open without a credential.
        """
        assert PublicRoutePolicy().is_public(method, path) is True

    def test_exactly_six_public_routes(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: the public list has six entries and only a decision changes that.
        """
        assert len(PublicRoutePolicy.PUBLIC_ROUTES) == 7  # six of DR-04 and /health/ready (R86)

    @pytest.mark.parametrize(
        ("method", "path"),
        [
            ("GET", "/admin/v1/tenants"),
            ("GET", "/admin/v1/auth/login"),
            ("DELETE", "/health/live"),
            ("POST", "/v1/faces"),
            ("GET", "/metrics"),
            ("GET", "/health/live/"),
            ("GET", "/health/live?x=1"),
            ("GET", "/health/live/../admin/v1/tenants"),
            ("GET", "/HEALTH/LIVE"),
            ("GET", ""),
            ("", "/health/live"),
        ],
    )
    def test_anything_else_is_not_public(self, method, path):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: any route, method, spelling or trick not on the list is guarded (closed by default).
        """
        assert PublicRoutePolicy().is_public(method, path) is False

    def test_method_is_case_insensitive_and_non_text_is_refused(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-02
        In plain words: a lower-case method matches, and a value that is not text is never public.
        """
        assert PublicRoutePolicy().is_public("get", "/health/live") is True
        assert PublicRoutePolicy().is_public(None, "/health/live") is False
        assert PublicRoutePolicy().is_public("GET", None) is False
