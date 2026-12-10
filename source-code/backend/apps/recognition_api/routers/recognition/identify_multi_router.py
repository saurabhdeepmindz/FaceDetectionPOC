"""
@file     apps/recognition_api/routers/recognition/identify_multi_router.py
@module   Device API: recognition
@description
  POST /v1/faces/identify-multi.
  In plain words: one photo of several people in, one answer per face out. It answers only when the platform owner has switched it on (off by default).
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.2.md
@pseudo-source none (R112)
@lld-synced v0.2
@status   built
@story    US-API02-019
@subtask  ST-API02-019-BE-04
@contract C-API02-04
@owasp   A01 A04 AC-SEC-API-02-23
"""
from fastapi import APIRouter, Depends, Request, Response
from fastapi.responses import JSONResponse

from apps.recognition_api.dependencies.app_guard_dependency import AppGuard
from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.dependencies.rate_limit_guard_dependency import RateLimitGuard, limit_headers
from apps.recognition_api.dependencies.tenant_dependency import TenantDependency
from apps.recognition_api.dependencies.tenant_gate_dependency import TenantGate
from apps.recognition_api.dependencies.tenant_limits_guard_dependency import AllowanceGuard
from apps.recognition_api.schemas.recognition.identify_multi_request_schema import IdentifyMultiRequest
from apps.recognition_api.schemas.recognition.identify_multi_response_schema import IdentifyMultiResponse
from config.recognition import RecognitionSettings
from libs.common import InvalidRequestException, Principal, SandboxKeyPolicy
from libs.tenants import FeatureNotEnabledException

router = APIRouter(prefix="/faces", tags=["identify"])


@router.post("/identify-multi")
async def identify_multi(request: Request, response: Response, principal: Principal = Depends(AppGuard("identify_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method identify_multi_router.identify_multi
    @story US-API02-019
    Guard (the identify permission), tenant from the key, the platform switch (403 FEATURE_NOT_ENABLED when off), the same limits as a check, the checked body, one pipeline
    call, the reply. A face that is refused is an entry of the reply (HTTP 200); a photo with no usable face is 422 NO_FACE.
    """
    scope = TenantDependency()(principal)
    await TenantGate()(request, scope.tenant_id, SandboxKeyPolicy.is_test_key(principal.subject_id))
    settings = getattr(request.app.state, "recognition_settings", None) or RecognitionSettings()
    if not settings.multi_face_enabled:
        raise FeatureNotEnabledException()
    await RateLimitGuard()(request, principal, response)
    await AllowanceGuard()(request, scope.tenant_id)
    try:
        body = await request.json()
    except ValueError:
        raise InvalidRequestException([("body", "not_json")]) from None
    command = IdentifyMultiRequest.from_body(body).to_command(scope.tenant_id or "", principal.subject_id)
    pipelines: PipelineDependency = getattr(request.app.state, "pipelines", None) or PipelineDependency()
    result = await pipelines.get_multi_pipeline().identify_many(command)
    reply = IdentifyMultiResponse.from_result(result, str(getattr(request.state, "request_id", ""))).model_dump(mode="json", exclude_none=True)
    return JSONResponse(reply, status_code=200, headers={"Cache-Control": "no-store", **limit_headers(response)})
