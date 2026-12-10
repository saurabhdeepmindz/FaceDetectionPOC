"""
@file    health_router.py
@module  health
@author  Deepmindz
@version 0.1.0
@since   2026-12-05
@status  built
"""
from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from libs.observability import ReadinessResult

router = APIRouter(prefix="/health", tags=["health"])


# Thin: route, dependency (guard), schema validation, one service call. No repository, no database tool.


@router.get("/live")
def live() -> dict:
    """Public liveness answer (DR-04): the process runs. It reads no data and carries no detail."""
    return {"status": "live"}


@router.get("/ready")
async def ready(request: Request) -> JSONResponse:
    """
    Public readiness answer: 200 when the database, the cache and (with the real models) the model files are there; otherwise 503 with the names that failed.
    It fails closed: with no readiness installed it answers 503. No detail, no reason, no data.
    """
    service = getattr(request.app.state, "readiness", None)  # no readiness installed: not ready (fails closed)
    request_id = str(getattr(request.state, "request_id", ""))
    result = await service.check() if service is not None else ReadinessResult(False, {})
    if result.ready:
        return JSONResponse(result.as_body(), headers={"Cache-Control": "no-store"})
    return JSONResponse(result.as_failure(request_id), status_code=503, headers={"Cache-Control": "no-store"})
