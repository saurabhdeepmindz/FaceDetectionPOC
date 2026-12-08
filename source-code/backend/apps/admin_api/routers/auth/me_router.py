"""
@file     apps/admin_api/routers/auth/me_router.py
@module   Session and credentials
@description
  me_router: who the signed-in person is.
  In plain words: a read-only call after each page load: the role of the current session, so the console can hide what the person may not use (owner decision CD-15).
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-021
@subtask  ST-LGN01-021-BE-09
@contract C-LGN01-10
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from libs.accounts import AdminRole
from libs.common import Principal, UnauthorizedException

PREFIX = "/admin/v1/auth"


def role_name(role: object) -> str:
    """The lower-case role name the console knows (`platform_super_admin` ...); a role the console does not know is refused."""
    try:
        return AdminRole(int(role)).name.lower()  # type: ignore[call-overload]
    except (TypeError, ValueError):
        raise UnauthorizedException("unknown role") from None


def build_me_router(principal_of: Callable[[Request], Awaitable[Principal]]) -> APIRouter:
    """
    @class me_router
    @story US-LGN01-021
    @subtask ST-LGN01-021-BE-09
    @contract C-LGN01-10
    @owasp A01 AC-SEC-LGN-01-04
    In plain words: `GET /admin/v1/auth/me` gives `{role}` for a valid session and the standard 401 otherwise. It never gives a name, an address, a tenant or a token.
    The answer is not kept by a browser or a proxy.
    @dependencies SessionDependency (injected as `principal_of`)
    Class RTM: US-LGN01-021 | ST-LGN01-021-BE-09 | C-LGN01-10 | A01 AC-SEC-LGN-01-04
    """
    router = APIRouter(prefix=PREFIX, tags=["auth"])

    async def session_principal(request: Request) -> Principal:
        return await principal_of(request)

    session_principal.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("/me")
    async def me(principal: Principal = Depends(session_principal)) -> JSONResponse:  # noqa: B008
        if principal.role is None or not principal.is_user():
            raise UnauthorizedException("not a console user")
        return JSONResponse({"role": role_name(principal.role)}, headers={"Cache-Control": "no-store"})

    return router
