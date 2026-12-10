"""
@file     apps/recognition_api/routers/enrollment/faces_router.py
@module   Device API: enrolment
@description
  The route `POST /faces/enroll` (served under /v1): guard, tenant from the key, checked request, one pipeline call, reply from the presenter.
  In plain words: thin; no repository and no database tool here.
@author   Project team
@version  0.2.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/routers/enrollment/faces_router.py
@lld-synced v0.1
@status   built
@story    US-API01-001
@subtask  ST-API01-001-BE-01
@contract C-API01-01
"""
import uuid

from fastapi import APIRouter, Depends, Request, Response
from fastapi.responses import JSONResponse

from apps.recognition_api.dependencies.app_guard_dependency import AppGuard
from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.dependencies.rate_limit_guard_dependency import RateLimitGuard, limit_headers
from apps.recognition_api.dependencies.tenant_dependency import TenantDependency
from apps.recognition_api.dependencies.tenant_gate_dependency import TenantGate
from apps.recognition_api.dependencies.tenant_limits_guard_dependency import FeatureGuard
from apps.recognition_api.presenters.enroll_response_presenter import EnrollResponsePresenter
from apps.recognition_api.schemas.enrollment.enroll_request_schema import EnrollRequest
from libs.common import InvalidRequestException, Principal, SandboxKeyPolicy, ServiceUnavailableException
from libs.tenants import Feature

router = APIRouter(prefix="/faces", tags=["faces"])


@router.post("/enroll")
async def enroll(request: Request, response: Response, principal: Principal = Depends(AppGuard("enroll_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method faces_router.enroll
    @story US-API01-001
    Guard, then tenant from the key, then the per-key limit (before any body or image work), then the checked body, then one pipeline call, then the reply.
    """
    scope = TenantDependency()(principal)
    await TenantGate()(request, scope.tenant_id, SandboxKeyPolicy.is_test_key(principal.subject_id))
    await RateLimitGuard()(request, principal, response)
    try:
        body = await request.json()
    except ValueError:
        raise InvalidRequestException([("body", "not_json")]) from None
    command = EnrollRequest.from_body(body).to_command(scope.tenant_id or "", principal.subject_id)
    if command.ir_image:
        await FeatureGuard()(request, scope.tenant_id, Feature.INFRARED)
    pipelines: PipelineDependency = getattr(request.app.state, "pipelines", None) or PipelineDependency()
    result = await pipelines.get_enrollment_pipeline().enroll(command)
    reply = EnrollResponsePresenter().present(result, str(getattr(request.state, "request_id", "")))
    return JSONResponse(reply, status_code=200, headers=limit_headers(response))


@router.delete("/{external_user_id}")
async def erase_face(external_user_id: str, request: Request, response: Response, group_id: str | None = None,
                     principal: Principal = Depends(AppGuard("erase_guard"))) -> JSONResponse:  # noqa: B008
    """
    @method faces_router.erase_face
    @story US-API07-001
    Erases the person and every face version of the tenant of the key; the reply holds only the deletion record id. 400 a bad id; 401 no key; 403 no `erase` scope (a key made for this, TBD-API07-B04); 404 no such person (also the answer on a second call); 429 over the limit.
    """
    scope = TenantDependency()(principal)
    await TenantGate()(request, scope.tenant_id, SandboxKeyPolicy.is_test_key(principal.subject_id))
    await RateLimitGuard()(request, principal, response)
    service = getattr(request.app.state, "erasure", None)
    if service is None:
        raise ServiceUnavailableException()
    record = await service.erase_by_outside_id(uuid.UUID(str(scope.tenant_id)), principal.subject_id, external_user_id, group_id)
    body = {"request_id": str(getattr(request.state, "request_id", "")), "outcome": "ok", "data": {"deletion_record_id": record}, "error": None}
    return JSONResponse(body, status_code=200, headers={"Cache-Control": "no-store", **limit_headers(response)})
