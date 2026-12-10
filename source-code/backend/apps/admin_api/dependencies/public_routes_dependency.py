"""
@file     apps/admin_api/dependencies/public_routes_dependency.py
@module   Access control
@description
  PublicRouteList: the written list of admin API routes that need no session.
  In plain words: every other route needs a session; a route added without a guard and not on this list fails the build.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/dependencies/public_routes_dependency.py
@lld-synced v0.1
@status   built
@story    US-LGN01-013
@subtask  ST-LGN01-013-BE-02
@contract -
"""
from __future__ import annotations

# Method and path, exact match only. `refresh` carries its own refresh cookie (the access value may be gone); logout needs a session;
# the link and set-up routes carry the one-time link or flow cookie. `/me` and the tenant routes are guarded.
PUBLIC = frozenset({
    ("POST", "/admin/v1/auth/login"),
    ("POST", "/admin/v1/auth/code"),
    ("POST", "/admin/v1/auth/refresh"),
    ("POST", "/admin/v1/auth/link/check"),
    ("POST", "/admin/v1/auth/password/set"),
    ("POST", "/admin/v1/auth/links/check"),
    ("POST", "/admin/v1/auth/set-password"),
    ("POST", "/admin/v1/auth/mfa/setup"),
    ("POST", "/admin/v1/auth/mfa/register"),
    ("POST", "/admin/v1/auth/reset-requests"),
    ("POST", "/admin/v1/devices/pair"),  # a device sends the pairing code it was given; no session exists yet
    ("GET", "/health/live"),
    ("GET", "/health/ready"),
})


class PublicRouteList:
    """
    @class PublicRouteList
    @story US-LGN01-013
    @subtask ST-LGN01-013-BE-02
    @owasp A01 AC-SEC-LGN-01-18
    In plain words: `paths()` is the written list; `is_public(method, path)` is true only for an exact entry.
    @dependencies none
    Class RTM: US-LGN01-013 | ST-LGN01-013-BE-02 | no contract | A01 AC-SEC-LGN-01-18
    """

    @staticmethod
    def paths() -> frozenset[tuple[str, str]]:
        """@method PublicRouteList.paths  The list, as (METHOD, path) pairs."""
        return PUBLIC

    @staticmethod
    def is_public(method: object, path: object) -> bool:
        """@method PublicRouteList.is_public  Exact match; anything odd (wrong type, other case in the path, trailing slash) stays guarded."""
        return isinstance(method, str) and isinstance(path, str) and (method.upper(), path) in PUBLIC
