"""
@file     apps/admin_api/routers/monitoring/reports_router.py
@module   Reports
@description
  The report route of the console: one CSV download by type, period and gate.
  In plain words: a signed-in tenant Administrator downloads a report of their own tenant; the tenant is never a parameter; only the names type, from, to and gate are read.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-001
@subtask  ST-API06-001-BE-02
@contract C-API06-01
@owasp   A01 A03 A09
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, Response

from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.common import Principal
from libs.telemetry import ReportService

PREFIX = "/admin/v1/reports"
NAMES = ("type", "from", "to", "gate")


def build_reports_router(service: ReportService, principal_of: Callable[[Request], Awaitable[Principal]]) -> APIRouter:
    """
    @class reports_router
    @story US-API06-001
    @subtask ST-API06-001-BE-02
    @contract C-API06-01
    @owasp A01 A03 A09
    In plain words: the route needs a signed-in person; the service decides the role and takes the tenant from the session.
    @dependencies ReportService
    Class RTM: US-API06-001 | ST-API06-001-BE-02 | C-API06-01 | A01 A03 A09
    """
    router = APIRouter(prefix=PREFIX, tags=["reports"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("/gates")
    async def get_gates(who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method reports_router.get_gates  200 {gates: [{id, name}]} of the tenant; 403 any role but tenant Administrator."""
        return NoStoreResponseUtil.apply(JSONResponse({"gates": await service.gates(who)}))

    @router.get("")
    async def get_report(request: Request, who: Principal = Depends(signed_in)) -> Response:  # noqa: B008
        """@method reports_router.get_report  200 a CSV attachment; 400 a bad type, day, gate or a period over 31 days; 403 any role but tenant Administrator; 429 more than 6 reports a minute."""
        query = {name: request.query_params.get(name) for name in NAMES}
        text, name = await service.build(who, query)
        return NoStoreResponseUtil.apply(Response(text.encode("utf-8"), media_type="text/csv; charset=utf-8", headers={"Content-Disposition": f'attachment; filename="{name}"'}))

    return router
