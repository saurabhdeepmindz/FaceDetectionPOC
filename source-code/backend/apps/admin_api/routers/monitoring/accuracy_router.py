"""
@file     apps/admin_api/routers/monitoring/accuracy_router.py
@module   Admin API
@description
  The routes of the Accuracy and Speed Dashboard.
  In plain words: `GET /admin/v1/kpis/parameters`, `/evaluations`, `/steps` and `/export?panel=` answer the table, the curves, the step times and the CSV of a panel; they only read, and there is no route that writes.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-001, US-TEN10-002, US-TEN10-003, US-TEN10-004
@subtask  ST-TEN10-001-BE-01
@contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
@owasp   A01 A03 A09 AC-SEC-TEN-17-02
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, Response

from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.common import Principal
from libs.telemetry import AccuracyDashboardService

PREFIX = "/admin/v1/kpis"
NAMES = ("run", "panel")


def build_accuracy_router(service: AccuracyDashboardService, principal_of: Callable[[Request], Awaitable[Principal]]) -> APIRouter:
    """
    @class accuracy_router
    @story US-TEN10-001, US-TEN10-002, US-TEN10-003, US-TEN10-004
    @subtask ST-TEN10-001-BE-01
    @contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
    @owasp A01 A03 A09 AC-SEC-TEN-17-02
    In plain words: every route needs a signed-in person; the service decides the role and takes the tenant from the session.
    @dependencies AccuracyDashboardService
    Class RTM: US-TEN10-001 | ST-TEN10-001-BE-01 | C-TEN10-01 | A01 A03 A09
    """
    router = APIRouter(prefix=PREFIX, tags=["kpis"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    def query_of(request: Request) -> dict[str, str | None]:
        return {name: request.query_params.get(name) for name in NAMES}

    @router.get("/parameters")
    async def get_parameters(request: Request, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method accuracy_router.get_parameters  200 the eight parameters with value, target and status, the source line and the age flag; 400 a bad run id; 403 a platform person; 404 a run that is not the tenant's."""
        return NoStoreResponseUtil.apply(JSONResponse(await service.parameters(who, query_of(request))))

    @router.get("/evaluations")
    async def get_evaluations(request: Request, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method accuracy_router.get_evaluations  200 the runs, the two curves of the chosen or latest run and the strictness in force; 400; 403; 404."""
        return NoStoreResponseUtil.apply(JSONResponse(await service.evaluations(who, query_of(request))))

    @router.get("/steps")
    async def get_steps(request: Request, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method accuracy_router.get_steps  200 the average time of each step of a check over the last 7 days and their total; 403 a platform person."""
        return NoStoreResponseUtil.apply(JSONResponse(await service.steps(who, query_of(request))))

    @router.get("/export")
    async def export_panel(request: Request, who: Principal = Depends(signed_in)) -> Response:  # noqa: B008
        """@method accuracy_router.export_panel  200 the CSV of the panel named by `panel` (parameters, threshold, spoof, steps); 400 an unknown panel; 403; 404; 429 more than 20 exports a minute."""
        text, name = await service.export_csv(who, query_of(request))
        return NoStoreResponseUtil.apply(Response(text.encode("utf-8"), media_type="text/csv; charset=utf-8", headers={"Content-Disposition": f'attachment; filename="{name}"'}))

    return router
