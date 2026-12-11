"""
@file     apps/admin_api/routers/monitoring/platform_dashboard_router.py
@module   Platform dashboard
@description
  The platform dashboard routes of the console.
  In plain words: a signed-in platform person reads the platform-wide tiles and graphs (counts and times only); a tenant person is refused; nothing can be changed here.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-020, US-PLT03-021
@subtask  ST-PLT03-020-BE-07
@contract C-PLT03-20
@owasp   A01 A03 AC-SEC-PLT-02-01
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.common import Principal
from libs.telemetry import PlatformDashboardService

PREFIX = "/admin/v1/platform/dashboard"
NAMES = ("from", "to", "tenant", "step")


def build_platform_dashboard_router(service: PlatformDashboardService, principal_of: Callable[[Request], Awaitable[Principal]]) -> APIRouter:
    """
    @class platform_dashboard_router
    @story US-PLT03-020, US-PLT03-021
    @subtask ST-PLT03-020-BE-07
    @contract C-PLT03-20
    @owasp A01 A03 AC-SEC-PLT-02-01
    In plain words: two read-only routes; the service decides the role.
    @dependencies PlatformDashboardService
    Class RTM: US-PLT03-020 | ST-PLT03-020-BE-07 | C-PLT03-20 | A01 A03
    """
    router = APIRouter(prefix=PREFIX, tags=["platform-dashboard"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("")
    async def get_summary(request: Request, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method platform_dashboard_router.get_summary  200 the tiles, outcome mix, refusal reasons and busiest tenants; 400 a bad period or tenant; 403 a tenant person."""
        return NoStoreResponseUtil.apply(JSONResponse(await service.summary(who, {n: request.query_params.get(n) for n in NAMES})))

    @router.get("/series")
    async def get_series(request: Request, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method platform_dashboard_router.get_series  200 the points of the graphs; 400 a bad filter; 403 a tenant person."""
        return NoStoreResponseUtil.apply(JSONResponse(await service.series(who, {n: request.query_params.get(n) for n in NAMES})))

    return router
