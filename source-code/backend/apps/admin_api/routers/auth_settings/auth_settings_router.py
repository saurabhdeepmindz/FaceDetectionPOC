"""
@file     apps/admin_api/routers/auth_settings/auth_settings_router.py
@module   Access control
@description
  The routes of the platform sign-in settings.
  In plain words: `GET` shows the lock limit and the idle minutes; `PUT` changes them. Only the two platform roles may read and only a Super Administrator may change.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-005
@subtask  ST-LGN01-005-BE-05
@contract C-LGN01-05
@owasp   A01 A03 A05
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from apps.admin_api.schemas.auth_settings import AuthSettingsChangeSchema
from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.accounts import AuthSettingsAdminService
from libs.common import Principal

PREFIX = "/admin/v1/platform/auth-settings"


def build_auth_settings_router(service: AuthSettingsAdminService, principal_of: Callable[[Request], Awaitable[Principal]]) -> APIRouter:
    """
    @class auth_settings_router
    @story US-LGN01-005
    @subtask ST-LGN01-005-BE-05
    @contract C-LGN01-05
    @owasp A01 A03 A05
    In plain words: both answers are no-store; the body names only the values to change.
    @dependencies AuthSettingsAdminService
    Class RTM: US-LGN01-005 | ST-LGN01-005-BE-05 | C-LGN01-05 | A01 A03 A05
    """
    router = APIRouter(prefix=PREFIX, tags=["auth-settings"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("")
    async def read(who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method auth_settings_router.read  200 each setting with its value, default and range; 403 a tenant person."""
        return NoStoreResponseUtil.apply(JSONResponse(await service.read(who)))

    @router.put("")
    async def change(body: AuthSettingsChangeSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method auth_settings_router.change  200 the settings after the change; 400 a number outside its range or nothing to change; 403 not a Super Administrator."""
        return NoStoreResponseUtil.apply(JSONResponse(await service.change(who, body.model_dump(exclude_none=True))))

    return router
