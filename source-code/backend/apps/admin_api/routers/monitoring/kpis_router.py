"""
@file     apps/admin_api/routers/monitoring/kpis_router.py
@module   Tenant dashboard
@description
  The dashboard routes of the console: the figures of a period and gate, the series of the graphs and the CSV of a panel.
  In plain words: a signed-in tenant Administrator or Viewer reads their own tenant's figures; the tenant is never a parameter; only the names from, to, gate, step, metric and format are read.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-003, US-TEN01-004, US-TEN01-005
@subtask  ST-TEN01-003-BE-13
@contract C-TEN01-03, C-TEN01-04, C-TEN01-05
@owasp   A01 A03 A09 AC-SEC-TEN-03-01
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, Response

from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.common import InvalidRequestException, Principal
from libs.telemetry import DashboardService

PREFIX = "/admin/v1/kpis"
NAMES = ("from", "to", "gate", "step", "metric")


def build_kpis_router(service: DashboardService, principal_of: Callable[[Request], Awaitable[Principal]]) -> APIRouter:
    """
    @class kpis_router
    @story US-TEN01-003, US-TEN01-004, US-TEN01-005
    @subtask ST-TEN01-003-BE-13
    @contract C-TEN01-03, C-TEN01-04, C-TEN01-05
    @owasp A01 A03 A09 AC-SEC-TEN-03-01
    In plain words: both routes need a signed-in person; the service decides the role and takes the tenant from the session.
    @dependencies DashboardService
    Class RTM: US-TEN01-003 | ST-TEN01-003-BE-13 | C-TEN01-03 | A01 A03 A09
    """
    router = APIRouter(prefix=PREFIX, tags=["kpis"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("")
    async def get_kpis(request: Request, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method kpis_router.get_kpis  200 the tiles, outcome mix, refusals by reason, allowance, state and gates; 400 a bad period or gate; 403 a platform person."""
        query = {name: request.query_params.get(name) for name in NAMES}
        return NoStoreResponseUtil.apply(JSONResponse(await service.summary(who, query)))

    @router.get("/series")
    async def get_series(request: Request, who: Principal = Depends(signed_in)) -> Response:  # noqa: B008
        """@method kpis_router.get_series  200 the points of the graphs, or with `format=csv` the table of the panel named by `metric`; 400 a bad filter; 403 a platform person; 429 more than 20 exports a minute."""
        query = {name: request.query_params.get(name) for name in NAMES}
        fmt = request.query_params.get("format")
        if fmt not in (None, "", "csv"):
            raise InvalidRequestException([("format", "invalid")])
        if fmt == "csv":
            text, name = await service.export_csv(who, query)
            return NoStoreResponseUtil.apply(Response(text.encode("utf-8"), media_type="text/csv; charset=utf-8", headers={"Content-Disposition": f'attachment; filename="{name}"'}))
        return NoStoreResponseUtil.apply(JSONResponse(await service.series(who, query)))

    return router
