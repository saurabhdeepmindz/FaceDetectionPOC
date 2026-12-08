"""
@file     apps/admin_api/routers/auth/session_router.py
@module   Admin API
@description
  Refresh and logout routes.
  In plain words: `POST /admin/v1/auth/refresh` swaps the refresh cookie for new values (or answers 401, with the idle minutes when the idle limit ended the session); `POST /admin/v1/auth/logout` ends the session on the server and always clears the cookies.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-004
@subtask  ST-LGN01-004-BE-01
@contract C-LGN01-04, C-LGN01-05
@owasp   A07 AC-SEC-LGN-01-09
"""
from collections.abc import Callable
from typing import Any

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from apps.admin_api.utils.auth_cookie_util import AuthCookieUtil
from libs.accounts import IdleSessionException, SessionLifecycleService, SessionService
from libs.common import UnauthorizedException

PREFIX = "/admin/v1/auth"


def build_session_router(lifecycle: SessionLifecycleService, sessions: SessionService, cookies: AuthCookieUtil,
                         names: Callable[[str], str], tenant_of: Callable[[Any], Any]) -> APIRouter:
    """
    @class session_router
    @story US-LGN01-004
    @subtask ST-LGN01-004-BE-01
    @contract C-LGN01-04, C-LGN01-05
    @owasp A07 AC-SEC-LGN-01-09
    In plain words: thin routes over the session lifecycle; logout needs a live session; `names("access" | "refresh")` gives the cookie name; a failed refresh also clears the cookies, so the console starts again from sign-in.
    @dependencies SessionLifecycleService, SessionService, AuthCookieUtil
    Class RTM: US-LGN01-004 | ST-LGN01-004-BE-01 | C-LGN01-04, C-LGN01-05 | A07 AC-SEC-LGN-01-09
    """
    router = APIRouter(prefix=PREFIX, tags=["auth"])

    def ended(body: dict[str, Any]) -> JSONResponse:
        response = JSONResponse(body, status_code=401)
        cookies.clear_session(response)
        return response

    @router.post("/refresh")
    async def refresh_route(request: Request) -> JSONResponse:
        """@method session_router.refresh  New values in new cookies; 401 SESSION_ENDED (with idle_minutes when idle) otherwise."""
        try:
            session = await lifecycle.refresh(request.cookies.get(names("refresh"), ""))
        except IdleSessionException as idle:
            return ended({"code": "SESSION_ENDED", "idle_minutes": idle.idle_minutes})
        except UnauthorizedException:
            return ended({"code": "SESSION_ENDED"})
        response = JSONResponse({"refreshed": True})
        cookies.set_session(response, session)
        return response

    async def live_session(request: Request) -> Any:
        return await sessions.validate(request.cookies.get(names("access"), ""))

    live_session.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.post("/logout")
    async def logout_route(row: Any = Depends(live_session)) -> JSONResponse:  # noqa: B008
        """@method session_router.logout  A live session only (401 otherwise); the server ends it first, then the cookies are cleared."""
        await lifecycle.sign_out(row.id, row.user_id, await tenant_of(row.user_id))
        response = JSONResponse({"signed_out": True})
        cookies.clear_session(response)
        return response

    return router
