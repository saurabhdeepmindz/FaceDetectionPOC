"""
@file     apps/admin_api/dependencies/session_dependency.py
@module   Access control
@description
  reads the session cookie, calls.
  In plain words: reads the session cookie, calls. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/dependencies/session_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001, US-SEC01-015
@subtask  ST-SEC01-001-BE-09
"""

from typing import Any

from fastapi import Request

from libs.common import Principal


class SessionDependency:
    """
    @class SessionDependency
    @story US-SEC01-001, US-SEC01-015
    @subtask ST-SEC01-001-BE-09
    @owasp A01 AC-SEC-PLT-01
    In plain words: the route guard of the console API; reads the session cookie and asks the access guard once.
    @dependencies AccessGuardService.authorize_session
    Class RTM: US-SEC01-001, US-SEC01-015 | ST-SEC01-001-BE-09 | no contract | A01 AC-SEC-PLT-01
    """

    is_access_guard = True  # the route inventory looks for this mark
    COOKIE = "fd_access"  # name of the session cookie; the sign-in card sets the same name

    def __init__(self, guard: Any, permission: str, cookie_name: str = COOKIE) -> None:
        self._guard, self._permission, self._cookie = guard, permission, cookie_name

    async def __call__(self, request: Request) -> Principal:
        """
        @method SessionDependency.__call__
        @story US-SEC01-001, US-SEC01-015
        One call to `AccessGuardService.authorize_session` with the cookie value (None when absent) and the tenant id
        named in the path, if the route has one. The principal is kept on `request.state`.
        """
        guard = self._guard if hasattr(self._guard, "authorize_session") else self._guard()
        principal = await guard.authorize_session(
            request.cookies.get(self._cookie), self._permission,
            request.path_params.get("tenant_id"), _context(request))
        request.state.principal = principal
        return principal


def _context(request: Request) -> dict[str, str]:
    """Route template (not the raw path, so ids do not blow up the counter), method and request id."""
    route = request.scope.get("route")
    return {"route": getattr(route, "path", "unmatched"), "method": request.method,
            "request_id": str(getattr(request.state, "request_id", ""))}
