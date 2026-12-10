"""
@file     config/console_routes.py
@module   Access control
@description
  ConsoleRoutes: the landing page and the console pages of each role.
  In plain words: where each role lands after sign-in and which pages it may open; a test compares this list with the front-end address map when that map exists.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/config/console_routes.py
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-07
@contract C-LGN01-02
"""
from libs.accounts import AdminRole

PLATFORM_PAGES = ("/platform/overview", "/platform/tenants", "/platform/administrators", "/platform/usage", "/platform/parameter-approvals", "/platform/parameter-history", "/platform/parameter-direct", "/platform/action-log", "/platform/sign-in-settings", "/platform/models", "/reset-requests")
TENANT_PAGES = ("/dashboard", "/employees", "/photo-upload", "/sites", "/api-keys", "/policy", "/usage", "/audit", "/users", "/accuracy", "/parameters", "/parameter-history", "/devices", "/reports", "/reset-requests")
SUPPORT_PAGES = tuple(p for p in PLATFORM_PAGES if p != "/reset-requests")  # support only reads; approving is for administrators
VIEWER_PAGES = tuple(p for p in TENANT_PAGES if p not in ("/users", "/reports", "/reset-requests"))  # a viewer reads; the user list, the reports and the reset requests are for administrators
LANDING = {AdminRole.PLATFORM_SUPER_ADMIN: "/platform/overview", AdminRole.PLATFORM_SUPPORT: "/platform/overview",
           AdminRole.TENANT_ADMIN: "/dashboard", AdminRole.TENANT_VIEWER: "/dashboard"}


class ConsoleRoutes:
    """
    @class ConsoleRoutes
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-07
    @contract C-LGN01-02
    In plain words: `landing_for(role)` is the first page after sign-in; `pages_for(role)` is every page the role may open (a page and the pages under it).
    An unknown role gets neither (the caller treats that as a refusal).
    @dependencies AdminRole
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-07 | C-LGN01-02
    """

    @staticmethod
    def landing_for(role: AdminRole) -> str | None:
        """The landing page of the role, or None for an unknown role."""
        return LANDING.get(role)

    @staticmethod
    def pages_for(role: AdminRole) -> tuple[str, ...]:
        """The pages the role may open; empty for an unknown role."""
        if role is AdminRole.PLATFORM_SUPER_ADMIN:
            return PLATFORM_PAGES
        if role is AdminRole.PLATFORM_SUPPORT:
            return SUPPORT_PAGES
        if role is AdminRole.TENANT_ADMIN:
            return TENANT_PAGES
        return VIEWER_PAGES if role is AdminRole.TENANT_VIEWER else ()
