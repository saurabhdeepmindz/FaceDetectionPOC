"""
@file     apps/recognition_api/routers/telemetry/telemetry_router.py
@module   Device API: telemetry
@description
  The key-based dashboard figures for integrators: `GET /v1/telemetry/summary` and `GET /v1/telemetry/series`.
  In plain words: the same figures as the console Dashboard (tiles, outcome mix, refusals by reason, allowance; graph points), read with an API key that has the `recognize` scope; the tenant comes from the key, never from the request; read only.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none (R87)
@lld-synced v0.1
@status   built
@story    US-TEN01-003, US-TEN01-004
@subtask  ST-TEN01-003-BE-15
@contract C-TEN01-03, C-TEN01-04
@owasp    A01 A03
"""
from fastapi import APIRouter, Depends, Request, Response
from fastapi.responses import JSONResponse

from apps.recognition_api.dependencies.app_guard_dependency import AppGuard
from apps.recognition_api.dependencies.rate_limit_guard_dependency import RateLimitGuard, limit_headers
from apps.recognition_api.dependencies.tenant_dependency import TenantDependency
from libs.common import Principal, RoleCode, ServiceUnavailableException

router = APIRouter(prefix="/telemetry", tags=["telemetry"])
NAMES = ("from", "to", "gate", "step")


async def _read(request: Request, response: Response, principal: Principal, call: str) -> JSONResponse:
    """The shared steps: tenant from the key, one hit counted, the query names kept, one service call."""
    scope = TenantDependency()(principal)
    await RateLimitGuard()(request, principal, response)
    service = getattr(request.app.state, "dashboard", None)
    if service is None:
        raise ServiceUnavailableException()
    # The key reads as a Viewer of its own tenant: read only, never the Administrator's rights.
    reader = Principal(kind=principal.kind, subject_id=principal.subject_id, tenant_id=scope.tenant_id, role=RoleCode.VIEWER, scopes=principal.scopes)
    query = {name: request.query_params.get(name) for name in NAMES}
    data = await getattr(service, call)(reader, query)
    return JSONResponse({"request_id": str(getattr(request.state, "request_id", "")), "outcome": "ok", "data": data, "error": None},
                        headers={"Cache-Control": "no-store", **limit_headers(response)})


@router.get("/summary")
async def get_summary(request: Request, response: Response, principal: Principal = Depends(AppGuard("telemetry_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method TelemetryRouter.get_summary
    @story US-TEN01-003
    The tiles, outcome mix, refusals by reason, allowance and state of the tenant of the key. 400 a bad period or gate; 401 no key; 403 no `recognize` scope; 429 over the limit.
    """
    return await _read(request, response, principal, "summary")


@router.get("/series")
async def get_series(request: Request, response: Response, principal: Principal = Depends(AppGuard("telemetry_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method TelemetryRouter.get_series
    @story US-TEN01-004
    The points of the graphs for the period (`step` day or hour). Same refusals as `summary`.
    """
    return await _read(request, response, principal, "series")
