"""
@file     apps/recognition_api/routers/liveness/liveness_router.py
@module   Device API: live person
@description
  POST /v1/faces/liveness.
  In plain words: the live-person check alone: no search, no match, no template.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/routers/liveness/liveness_router.py
@lld-synced v0.1
@status   built
@story    US-API03-001
@subtask  ST-API03-001-BE-03
@contract C-API03-01
"""

from fastapi import APIRouter, Depends, Request, Response
from fastapi.responses import JSONResponse

from apps.recognition_api.dependencies.app_guard_dependency import AppGuard
from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.dependencies.rate_limit_guard_dependency import RateLimitGuard, limit_headers
from apps.recognition_api.dependencies.tenant_dependency import TenantDependency
from apps.recognition_api.dependencies.tenant_limits_guard_dependency import AllowanceGuard, FeatureGuard
from apps.recognition_api.presenters.liveness_response_presenter import LivenessResponsePresenter
from apps.recognition_api.schemas.liveness.liveness_request_schema import LivenessRequest
from libs.common import InvalidRequestException, Principal
from libs.liveness import LivenessVerdict
from libs.tenants import Feature

router = APIRouter(prefix="/faces", tags=["liveness"])


@router.post("/liveness")
async def check(request: Request, response: Response, principal: Principal = Depends(AppGuard("liveness_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method liveness_router.check
    @story US-API03-001
    Guard, tenant from the key, one hit counted, the checked body, one recorded run, the reply. A spoof is HTTP 422 with its code.
    """
    scope = TenantDependency()(principal)
    await RateLimitGuard()(request, principal, response)
    await FeatureGuard()(request, scope.tenant_id, Feature.STANDALONE_LIVENESS)
    await AllowanceGuard()(request, scope.tenant_id)  # R119: a standalone check is a check: it counts against the tenant's monthly allowance like verify and identify
    try:
        body = await request.json()
    except ValueError:
        raise InvalidRequestException([("body", "not_json")]) from None
    command = LivenessRequest.from_body(body).to_command(scope.tenant_id or "", principal.subject_id)
    if command.ir_image:
        await FeatureGuard()(request, scope.tenant_id, Feature.INFRARED)
    pipelines: PipelineDependency = getattr(request.app.state, "pipelines", None) or PipelineDependency()
    request_id = str(getattr(request.state, "request_id", ""))
    seen = await pipelines.get_liveness_pipeline().run_recorded(command.tenant_id, command.key_id, request_id, list(command.photos),
                                                                command.ir_image, command.challenge_id)
    verdict = LivenessVerdict(True, seen["tier"], float(seen["score"] or 0.0), seen["pass_code"] or "LIVE_MULTI_FRAME_VERIFIED",
                              bool(seen["weaker_tier"]), False, dict(seen["signals"]))
    reply = LivenessResponsePresenter().present(verdict, request_id, tuple(principal.scopes))
    return JSONResponse(reply, status_code=200, headers={"Cache-Control": "no-store", **limit_headers(response)})
