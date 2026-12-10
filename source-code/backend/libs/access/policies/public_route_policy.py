"""
@file     libs/access/policies/public_route_policy.py
@module   Access control
@description
  the six public routes are one constant (DR-04); every other route is guarded.
  In plain words: the six public routes are one constant (DR-04); every other route is guarded.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/access/policies/public_route_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001
@subtask  ST-SEC01-001-BE-02
"""

from __future__ import annotations


class PublicRoutePolicy:
    """
    @class PublicRoutePolicy
    @story US-SEC01-001
    @subtask ST-SEC01-001-BE-02
    In plain words: the six public routes are one constant; an exact match only, so anything odd stays guarded.
    @dependencies none
    Class RTM: US-SEC01-001 | ST-SEC01-001-BE-02 | no contract
    """

    # DR-04: health checks (live and ready), sign-in, set-password, forgot-password, second factor, link redeem.
    PUBLIC_ROUTES: frozenset[tuple[str, str]] = frozenset(
        {
            ("GET", "/health/live"),
            ("GET", "/health/ready"),  # R86: readiness (US-API06-002); says only ok or failed per need
            ("POST", "/admin/v1/auth/login"),
            ("POST", "/admin/v1/auth/set-password"),
            ("POST", "/admin/v1/auth/reset-requests"),
            ("POST", "/admin/v1/auth/mfa"),
            ("POST", "/admin/v1/auth/links/check"),
        }
    )

    def is_public(self, method: str, path: str) -> bool:
        """
        @method PublicRoutePolicy.is_public
        @story US-SEC01-001
        """
        if not isinstance(method, str) or not isinstance(path, str):
            return False
        return (method.upper(), path) in self.PUBLIC_ROUTES
