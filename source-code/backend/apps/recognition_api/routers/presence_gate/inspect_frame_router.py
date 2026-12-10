"""
@file     apps/recognition_api/routers/presence_gate/inspect_frame_router.py
@module   Device API: presence gate
@description
  POST /v1/faces/inspect-frame.
  In plain words: one frame in, a ready flag, a code, a hint and the figures out: how the person should stand.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/apps/recognition_api/routers/presence_gate/inspect_frame_router.py
@lld-synced v0.1
@status   built
@story    US-API04-005
@subtask  ST-API04-005-BE-01
@contract C-API04-05
"""

from fastapi import APIRouter, Depends, Request, Response
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse

from apps.recognition_api.dependencies.app_guard_dependency import AppGuard
from apps.recognition_api.dependencies.rate_limit_guard_dependency import RateLimitGuard, limit_headers
from apps.recognition_api.dependencies.tenant_dependency import TenantDependency
from apps.recognition_api.presenters.inspect_frame_presenter import InspectFramePresenter
from apps.recognition_api.schemas.presence_gate.inspect_frame_request_schema import InspectFrameRequest
from libs.common import InvalidRequestException, Principal, ServiceUnavailableException

router = APIRouter(prefix="/faces", tags=["presence-gate"])


@router.post("/inspect-frame")
async def post_inspect_frame(request: Request, response: Response, principal: Principal = Depends(AppGuard("inspect_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method InspectFrameRouter.post_inspect_frame
    @story US-API04-005
    Guard, tenant from the key, one hit counted (a flood is 429), the checked body, one service call, the reply. No log row is written.
    No service installed: 503.
    """
    scope = TenantDependency()(principal)
    await RateLimitGuard()(request, principal, response)
    try:
        body = await request.json()
    except ValueError:
        raise InvalidRequestException([("body", "not_json")]) from None
    checked = InspectFrameRequest.from_body(body)
    service = getattr(request.app.state, "inspect_frame", None)
    if service is None:
        raise ServiceUnavailableException()
    prepare = getattr(service, "prepare", None)  # a service that keeps saved limits loads them first
    if prepare is not None:
        await prepare(scope.tenant_id or "")
    result = await run_in_threadpool(service.inspect, scope.tenant_id or "", checked.image_bytes(), checked.mode)
    reply = InspectFramePresenter().present(result, str(getattr(request.state, "request_id", "")))
    return JSONResponse(reply, status_code=200, headers={"Cache-Control": "no-store", **limit_headers(response)})
