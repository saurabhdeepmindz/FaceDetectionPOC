"""
@file     apps/admin_api/routers/health/health_router.py
@module   Operations
@description
  The liveness route of the admin API.
  In plain words: `GET /health/live` answers {"status": "live"} when the process runs. It reads no data, needs no sign-in and shows nothing else; the container health check and the load balancer use it.
@author   Project team
@version  0.1.0
@lld      EPIC-API-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API08-001
@subtask  ST-API08-001-BE-09
@contract none
@owasp    A05
"""
from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from libs.observability import ReadinessResult


def build_health_router() -> APIRouter:
    """
    @class health_router
    @story US-API08-001
    @subtask ST-API08-001-BE-09
    @owasp A05
    In plain words: two public routes; `/health/live` reads no data; `/health/ready` says ok or failed for the database and the cache, nothing else.
    Class RTM: US-API08-001 | ST-API08-001-BE-09 | no contract | A05
    """
    router = APIRouter(prefix="/health", tags=["health"])

    @router.get("/live")
    def live() -> dict[str, str]:
        return {"status": "live"}

    @router.get("/ready")
    async def ready(request: Request) -> JSONResponse:
        service = getattr(request.app.state, "readiness", None)  # no readiness installed: not ready (fails closed)
        request_id = str(getattr(request.state, "request_id", ""))
        result = await service.check() if service is not None else ReadinessResult(False, {})
        if result.ready:
            return JSONResponse(result.as_body(), headers={"Cache-Control": "no-store"})
        return JSONResponse(result.as_failure(request_id), status_code=503, headers={"Cache-Control": "no-store"})

    return router
