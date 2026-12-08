"""
@file     apps/recognition_api/routers/recognition/verify_router.py
@module   Device API: recognition
@description
  The route `POST /faces/verify` (served under /v1): guard, tenant from the key, checked request, one pipeline call, reply from the presenter.
  In plain words: thin; no repository and no database tool here.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/routers/recognition/verify_router.py
@lld-synced v0.1
@status   built
@story    US-API02-001
@subtask  ST-API02-001-BE-04
@contract C-API02-01
"""

from fastapi import APIRouter, Depends, Request, Response
from fastapi.responses import JSONResponse

from apps.recognition_api.dependencies.app_guard_dependency import AppGuard
from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.dependencies.rate_limit_guard_dependency import RateLimitGuard, limit_headers
from apps.recognition_api.dependencies.tenant_dependency import TenantDependency
from apps.recognition_api.dependencies.tenant_gate_dependency import TenantGate
from apps.recognition_api.dependencies.tenant_limits_guard_dependency import AllowanceGuard
from apps.recognition_api.presenters.verify_response_presenter import VerifyResponsePresenter
from apps.recognition_api.schemas.recognition.verify_request_schema import VerifyRequest
from libs.common import InvalidRequestException, Principal, SandboxKeyPolicy

router = APIRouter(prefix="/faces", tags=["verify"])


@router.post("/verify")
async def verify(request: Request, response: Response, principal: Principal = Depends(AppGuard("verify_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method verify_router.verify
    @story US-API02-001
    Guard, then tenant from the key, then the checked body, then one pipeline call, then the reply. A non-match is HTTP 200.
    """
    scope = TenantDependency()(principal)
    await TenantGate()(request, scope.tenant_id, SandboxKeyPolicy.is_test_key(principal.subject_id))
    await RateLimitGuard()(request, principal, response)
    await AllowanceGuard()(request, scope.tenant_id)
    try:
        body = await request.json()
    except ValueError:
        raise InvalidRequestException([("body", "not_json")]) from None
    command = VerifyRequest.from_body(body).to_command(scope.tenant_id or "", principal.subject_id)
    pipelines: PipelineDependency = getattr(request.app.state, "pipelines", None) or PipelineDependency()
    result = await pipelines.get_verify_pipeline().verify(command)
    return JSONResponse(VerifyResponsePresenter().present(result, str(getattr(request.state, "request_id", ""))), status_code=200, headers=limit_headers(response))
