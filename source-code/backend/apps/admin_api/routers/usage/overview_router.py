"""
@file     apps/admin_api/routers/usage/overview_router.py
@module   Platform overview
@description
  The platform overview route of the console.
  In plain words: a signed-in platform person reads the counts of tenants by state, the checks of this month, the busiest tenants and those close to their allowance; nothing can be changed here.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-005
@subtask  ST-PLT03-005-BE-05
@contract C-PLT03-03
@owasp   A01 AC-SEC-PLT-02-01
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.common import Principal
from libs.usage import PlatformOverviewService

PREFIX = "/admin/v1/overview"


def build_overview_router(overview: PlatformOverviewService, principal_of: Callable[[Request], Awaitable[Principal]]) -> APIRouter:
    """
    @class overview_router
    @story US-PLT03-005
    @subtask ST-PLT03-005-BE-05
    @contract C-PLT03-03
    @owasp A01 AC-SEC-PLT-02-01
    In plain words: one read-only route; the service decides the role.
    @dependencies PlatformOverviewService
    Class RTM: US-PLT03-005 | ST-PLT03-005-BE-05 | C-PLT03-03 | A01 AC-SEC-PLT-02-01
    """
    router = APIRouter(prefix=PREFIX, tags=["overview"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("")
    async def read_overview(who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method overview_router.read_overview  200 the overview; 401 no session; 403 a tenant person."""
        return NoStoreResponseUtil.apply(JSONResponse(await overview.build(who)))

    return router
