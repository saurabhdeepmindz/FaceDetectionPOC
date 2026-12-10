"""
@file     apps.admin_api.routers.platform_models/models_router.py
@module   Platform models and parameters
@description
  The models and parameters route of the platform console.
  In plain words: one read-only route; both platform roles read the face models in use and the default parameters; a tenant person is refused; nothing can be changed here.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-001
@subtask  ST-PLT05-001-BE-02
@contract C-PLT05-01
@owasp   A01
"""
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from apps.admin_api.dependencies.platform_role_dependency import PlatformRoleDependency
from libs.common import Principal

PREFIX = "/admin/v1/platform/models"


def build_models_router(describe: Callable[[], dict[str, Any]], roles: PlatformRoleDependency, principal_of: Callable[[Request], Awaitable[Principal]]) -> APIRouter:
    """
    @class models_router
    @story US-PLT05-001
    @subtask ST-PLT05-001-BE-02
    @contract C-PLT05-01
    @owasp A01
    In plain words: `GET` gives `{mode, models, groups, note}` to a Super Administrator or a Support person; any other role is refused; the answer is never cached.
    @dependencies PlatformRoleDependency
    Class RTM: US-PLT05-001 | ST-PLT05-001-BE-02 | C-PLT05-01 | A01
    """
    router = APIRouter(prefix=PREFIX, tags=["platform-models"])

    async def platform_reader(request: Request) -> Principal:
        return roles.require_platform_read(await principal_of(request))

    platform_reader.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("")
    async def read_models(principal: Principal = Depends(platform_reader)) -> JSONResponse:  # noqa: B008
        """@method models_router.read_models  200 the mode, the models and the parameter groups; 401 no session; 403 a tenant person."""
        return JSONResponse(describe(), headers={"Cache-Control": "no-store"})

    return router
