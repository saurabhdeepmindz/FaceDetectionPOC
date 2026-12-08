"""
@file     apps/recognition_api/routers/liveness/challenge_router.py
@module   Device API: live person
@description
  POST /v1/sessions/challenge.
  In plain words: a key asks for a one-time challenge before a burst capture; the tenant comes from the key.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/routers/liveness/challenge_router.py
@lld-synced v0.1
@status   built
@story    US-API03-006
@subtask  ST-API03-006-BE-02
@contract C-API03-02
"""

from fastapi import APIRouter, Depends, Request, Response
from fastapi.responses import JSONResponse

from apps.recognition_api.dependencies.app_guard_dependency import AppGuard
from apps.recognition_api.dependencies.rate_limit_guard_dependency import RateLimitGuard
from apps.recognition_api.dependencies.tenant_dependency import TenantDependency
from apps.recognition_api.schemas.liveness.challenge_response_schema import ChallengeResponse
from libs.common import Principal, ServiceUnavailableException

router = APIRouter(prefix="/sessions", tags=["challenge"])


@router.post("/challenge")
async def issue(request: Request, response: Response, flash: bool = False, principal: Principal = Depends(AppGuard("challenge_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method challenge_router.issue
    @story US-API03-006
    Guard, tenant from the key, one hit counted (a flood is 429), one challenge from the service, one log row, the reply.
    No service or no log installed: 503 (fail closed).
    """
    scope = TenantDependency()(principal)
    await RateLimitGuard()(request, principal, response)
    service, records = getattr(request.app.state, "challenges", None), getattr(request.app.state, "call_records", None)
    if service is None or records is None:
        raise ServiceUnavailableException()
    issued = service.issue(scope.tenant_id or "", with_flash=flash)
    request_id = str(getattr(request.state, "request_id", ""))
    await records.record(scope.tenant_id or "", principal.subject_id, "", "success", request_id, {}, None, call="challenge")
    body = ChallengeResponse.from_challenge(issued, request_id)
    headers = {"Cache-Control": "no-store", **{k: v for k, v in response.headers.items() if k.lower().startswith("x-ratelimit")}}
    return JSONResponse(body.model_dump(mode="json"), status_code=200, headers=headers)
