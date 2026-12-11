"""
@file     apps/recognition_api/routers/telemetry/telemetry_router.py
@module   Device API: telemetry
@description
  The key-based dashboard figures for integrators: `GET /v1/telemetry/summary` and `/series`, and (R118) the accuracy and speed figures: `/parameters`, `/evaluations`, `/steps` and `/export?panel=`.
  In plain words: (R118: the accuracy routes read what the console's Accuracy and Speed page reads, with the same service; the export is the only one that writes, and only an audit entry.) the same figures as the console Dashboard (tiles, outcome mix, refusals by reason, allowance; graph points), read with an API key that has the `recognize` scope; the tenant comes from the key, never from the request; read only.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none (R87)
@lld-synced v0.1
@status   built
@story    US-TEN01-003, US-TEN01-004, US-TEN10-005
@subtask  ST-TEN01-003-BE-15, ST-TEN10-005-BE-01
@contract C-TEN01-03, C-TEN01-04, C-TEN10-05, C-TEN10-06, C-TEN10-07
@owasp    A01 A03
"""
from typing import Any

from fastapi import APIRouter, Depends, Request, Response
from fastapi.responses import JSONResponse, Response as PlainResponse

from apps.recognition_api.dependencies.app_guard_dependency import AppGuard
from apps.recognition_api.dependencies.rate_limit_guard_dependency import RateLimitGuard, limit_headers
from apps.recognition_api.dependencies.tenant_dependency import TenantDependency
from libs.common import Principal, RoleCode, ServiceUnavailableException

router = APIRouter(prefix="/telemetry", tags=["telemetry"])
NAMES = ("from", "to", "gate", "step")
ACCURACY_NAMES = ("run", "panel")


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


async def _accuracy(request: Request, response: Response, principal: Principal, call: str) -> Any:
    """R118: the shared steps of the accuracy routes: tenant from the key, one hit counted, the service of the console's Accuracy page, the key as a read-only Viewer."""
    scope = TenantDependency()(principal)
    await RateLimitGuard()(request, principal, response)
    service = getattr(request.app.state, "accuracy", None)
    if service is None:
        raise ServiceUnavailableException()
    reader = Principal(kind=principal.kind, subject_id=principal.subject_id, tenant_id=scope.tenant_id, role=RoleCode.VIEWER, scopes=principal.scopes)
    query = {name: request.query_params.get(name) for name in ACCURACY_NAMES}
    return await getattr(service, call)(reader, query)


def _envelope(request: Request, response: Response, data: Any) -> JSONResponse:
    return JSONResponse({"request_id": str(getattr(request.state, "request_id", "")), "outcome": "ok", "data": data, "error": None},
                        headers={"Cache-Control": "no-store", **limit_headers(response)})


@router.get("/parameters")
async def get_parameters(request: Request, response: Response, principal: Principal = Depends(AppGuard("telemetry_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method TelemetryRouter.get_parameters
    @story US-TEN10-005
    The eight accuracy and speed parameters with value, target and status, and the source line of the run (`run` a run number, default the latest). 400 a bad run id; 404 a run of another tenant.
    """
    return _envelope(request, response, await _accuracy(request, response, principal, "parameters"))


@router.get("/evaluations")
async def get_evaluations(request: Request, response: Response, principal: Principal = Depends(AppGuard("telemetry_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method TelemetryRouter.get_evaluations
    @story US-TEN10-005
    The stored runs, the two curves of the chosen or latest run and the strictness in force. Same refusals as `parameters`.
    """
    return _envelope(request, response, await _accuracy(request, response, principal, "evaluations"))


@router.get("/steps")
async def get_steps(request: Request, response: Response, principal: Principal = Depends(AppGuard("telemetry_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method TelemetryRouter.get_steps
    @story US-TEN10-005
    The average time of each step of a check over the last 7 days and their total.
    """
    return _envelope(request, response, await _accuracy(request, response, principal, "steps"))


@router.get("/export")
async def export_panel(request: Request, response: Response, principal: Principal = Depends(AppGuard("telemetry_guard"))) -> PlainResponse:  # noqa: B008
    """
    @method TelemetryRouter.export_panel
    @story US-TEN10-005
    The CSV of one panel (`panel` = parameters, threshold, spoof or steps; `run` optional). 400 an unknown panel; the export is recorded in the audit log; more than 20 a minute is 429. No audit store: 503 and no file.
    """
    text, name = await _accuracy(request, response, principal, "export_csv")
    return PlainResponse(text.encode("utf-8"), media_type="text/csv; charset=utf-8",
                         headers={"Content-Disposition": f'attachment; filename="{name}"', "Cache-Control": "no-store", **limit_headers(response)})
