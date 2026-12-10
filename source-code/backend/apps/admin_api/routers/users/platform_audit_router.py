"""
@file     apps/admin_api/routers/users/platform_audit_router.py
@module   Admin API
@description
  The route that reads the action log of the platform administrators.
  In plain words: `GET /admin/v1/platform-audit` gives a page of what platform administrators did, newest first; there is no route that changes or deletes an entry.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT04-007
@subtask  ST-PLT04-007-BE-06
@contract C-PLT04-07
@owasp   A01 A09 AC-SEC-PLT-08-01
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.audit import PlatformAuditReadService
from libs.common import Principal

PREFIX = "/admin/v1/platform-audit"
NAMES = ("from", "to", "limit", "before")


def build_platform_audit_router(audit: PlatformAuditReadService, principal_of: Callable[[Request], Awaitable[Principal]]) -> APIRouter:
    """
    @class platform_audit_router
    @story US-PLT04-007
    @subtask ST-PLT04-007-BE-06
    @contract C-PLT04-07
    @owasp A01 A09 AC-SEC-PLT-08-01
    In plain words: a signed-in person is needed; the service decides the role (Super Administrator and Support, read only) and checks the filters.
    @dependencies PlatformAuditReadService
    Class RTM: US-PLT04-007 | ST-PLT04-007-BE-06 | C-PLT04-07 | A01 A09
    """
    router = APIRouter(prefix=PREFIX, tags=["platform-audit"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("")
    async def read_audit(request: Request, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method platform_audit_router.read_audit  200 `{items, next_before}`; 400 a bad filter; 403 a tenant person."""
        return NoStoreResponseUtil.apply(JSONResponse(await audit.read(who, {name: request.query_params.get(name) for name in NAMES})))

    return router
