"""
@file     apps/recognition_api/routers/recognition/identify_router.py
@module   Device API: recognition
@description
  The route `POST /faces/identify` (served under /v1): guard, tenant from the key, checked request, one pipeline call, reply from the presenter.
  In plain words: thin; the key's scopes decide whether the ranked candidates are shown.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/routers/recognition/identify_router.py
@lld-synced v0.1
@status   built
@story    US-API02-003
@subtask  ST-API02-003-BE-01
@contract C-API02-02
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
from apps.recognition_api.schemas.recognition.identify_request_schema import IdentifyRequest
from libs.common import InvalidRequestException, Principal, SandboxKeyPolicy

router = APIRouter(prefix="/faces", tags=["identify"])


@router.post("/identify")
async def identify(request: Request, response: Response, principal: Principal = Depends(AppGuard("identify_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method identify_router.identify
    @story US-API02-003
    Guard, tenant from the key, checked body, one pipeline call, reply. A non-match is HTTP 200.
    """
    scope = TenantDependency()(principal)
    await TenantGate()(request, scope.tenant_id, SandboxKeyPolicy.is_test_key(principal.subject_id))
    await RateLimitGuard()(request, principal, response)
    await AllowanceGuard()(request, scope.tenant_id)
    try:
        body = await request.json()
    except ValueError:
        raise InvalidRequestException([("body", "not_json")]) from None
    command = IdentifyRequest.from_body(body).to_command(scope.tenant_id or "", principal.subject_id)
    pipelines: PipelineDependency = getattr(request.app.state, "pipelines", None) or PipelineDependency()
    result = await pipelines.get_identify_pipeline().identify(command)
    reply = IdentifyResponsePresenter().present(result, str(getattr(request.state, "request_id", "")), command.tenant_id, command.group_id,
                                                sorted(principal.scopes))
    return JSONResponse(reply, status_code=200, headers=limit_headers(response))
