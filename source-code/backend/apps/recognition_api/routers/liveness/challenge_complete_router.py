"""
@file     apps/recognition_api/routers/liveness/challenge_complete_router.py
@module   Device API: live person
@description
  POST /v1/faces/challenge-complete.
  In plain words: finishes a verify or identify that was answered with HEAD_TURN_CHALLENGE_REQUIRED; the reply is the same as the reply of that call.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R106)
@lld-synced v0.2
@status   built
@story    US-API03-018
@subtask  ST-API03-018-BE-07
@contract C-API03-03
"""

from fastapi import APIRouter, Depends, Request, Response
from fastapi.responses import JSONResponse

from apps.recognition_api.dependencies.app_guard_dependency import AppGuard
from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.dependencies.rate_limit_guard_dependency import RateLimitGuard, limit_headers
from apps.recognition_api.dependencies.tenant_dependency import TenantDependency
from apps.recognition_api.dependencies.tenant_gate_dependency import TenantGate
from apps.recognition_api.dependencies.tenant_limits_guard_dependency import AllowanceGuard
from apps.recognition_api.presenters.identify_response_presenter import IdentifyResponsePresenter
from apps.recognition_api.presenters.verify_response_presenter import VerifyResponsePresenter
from apps.recognition_api.schemas.liveness.challenge_complete_request_schema import ChallengeCompleteRequest
from libs.common import InvalidRequestException, Principal, SandboxKeyPolicy

router = APIRouter(prefix="/faces", tags=["challenge"])


@router.post("/challenge-complete")
async def complete(request: Request, response: Response, principal: Principal = Depends(AppGuard("verify_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method challenge_complete_router.complete
    @story US-API03-018
    Guard (the same permission as verify and identify), tenant from the key, the same limits as a check, the checked body, one pipeline call that uses the
    token once, then the reply of the call the token belongs to. An unknown, used, ended or foreign token is INVALID_OR_REPLAYED_CHALLENGE (422).
    """
    scope = TenantDependency()(principal)
    await TenantGate()(request, scope.tenant_id, SandboxKeyPolicy.is_test_key(principal.subject_id))
    await RateLimitGuard()(request, principal, response)
    await AllowanceGuard()(request, scope.tenant_id)
    try:
        body = await request.json()
    except ValueError:
        raise InvalidRequestException([("body", "not_json")]) from None
    command = ChallengeCompleteRequest.from_body(body).to_command(scope.tenant_id or "", principal.subject_id)
    pipelines: PipelineDependency = getattr(request.app.state, "pipelines", None) or PipelineDependency()
    done = await pipelines.get_complete_pipeline().complete(command.tenant_id, command.key_id, command.token, command.photos)
    request_id = str(getattr(request.state, "request_id", ""))
    if done["call"] == "verify":
        reply = VerifyResponsePresenter().present(done["result"], request_id)
    else:
        reply = IdentifyResponsePresenter().present(done["result"], request_id, command.tenant_id, done["group_id"], sorted(principal.scopes))
    return JSONResponse(reply, status_code=200, headers={"Cache-Control": "no-store", **limit_headers(response)})
