"""
@file     apps/recognition_api/routers/health/metrics_router.py
@module   Operations
@description
  GET /metrics: the counters and timings in the Prometheus text format, for the monitoring system.
  In plain words: only the monitoring network or the monitoring token may read it; nothing about a person, key or tenant is in it.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-003
@subtask  ST-API06-003-BE-04
@owasp    A01 A02 AC-SEC-API-06-02
"""
from fastapi import APIRouter, Depends, Request
from fastapi.responses import Response

from libs.common import ForbiddenException, ServiceUnavailableException
from libs.observability import MetricsAccessPolicy

router = APIRouter(tags=["health"])


class MetricsAccess:
    """The guard of the route: asks the access policy built from the settings; closed when nothing is set."""

    is_access_guard = True

    async def __call__(self, request: Request) -> None:
        policy = getattr(request.app.state, "metrics_access", None)
        if policy is None or getattr(request.app.state, "metrics", None) is None:
            raise ServiceUnavailableException()
        peer = request.client.host if request.client else None
        if not policy.allows(peer, request.headers.get("authorization")):
            raise ForbiddenException("metrics_not_allowed")


def build_access(settings) -> MetricsAccessPolicy:
    return MetricsAccessPolicy(settings.metrics_allowed_networks, None if settings.metrics_token is None else settings.metrics_token.get_secret_value())


@router.get("/metrics")
async def metrics(request: Request, _: None = Depends(MetricsAccess())) -> Response:  # noqa: B008
    """The metrics text. 403 from outside the monitoring network without the token; 503 when metrics are not installed."""
    return Response(request.app.state.metrics.exposition(), media_type="text/plain; version=0.0.4", headers={"Cache-Control": "no-store"})
