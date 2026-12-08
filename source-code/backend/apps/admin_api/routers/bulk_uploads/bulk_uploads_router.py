"""
@file     apps/admin_api/routers/bulk_uploads/bulk_uploads_router.py
@module   Admin API
@description
  Routes of the bulk upload: start one, and read its progress and report.
  In plain words: an Administrator only; the start needs an Idempotency-Key and answers at once with the job; the job is named by an opaque id (a UUID); nothing is cached.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-003, US-TEN03-004
@subtask  ST-TEN03-003-BE-05
@contract C-TEN03-03
@owasp   A01 A03 A04 AC-SEC-TEN-10-02
"""
import uuid
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from apps.admin_api.schemas.bulk_uploads.bulk_upload_schema import BulkUploadSchema
from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.bulk_upload import BulkUploadService
from libs.common import InvalidRequestException, Principal, TenantScope
from libs.database import IdempotencyGuard

PREFIX = "/admin/v1/bulk-uploads"
KEY_HEADER = "Idempotency-Key"


def build_bulk_uploads_router(service: BulkUploadService, principal_of: Callable[[Request], Awaitable[Principal]], guard: IdempotencyGuard) -> APIRouter:
    """
    @class bulk_uploads_router
    @story US-TEN03-003, US-TEN03-004
    @subtask ST-TEN03-003-BE-05
    @contract C-TEN03-03
    @owasp A01 A03 A04 AC-SEC-TEN-10-02
    In plain words: a signed-in person is needed; the service decides the role and the tenant again; another tenant's job and an unknown one give the same 404.
    @dependencies BulkUploadService, IdempotencyGuard
    Class RTM: US-TEN03-003, US-TEN03-004 | ST-TEN03-003-BE-05 | C-TEN03-03 | A01 A03 A04 AC-SEC-TEN-10-02
    """
    router = APIRouter(prefix=PREFIX, tags=["bulk-uploads"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.post("", status_code=201)
    async def start_upload(body: BulkUploadSchema, request: Request, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method bulk_uploads_router.start_upload  201 the job (queued, or done when no row can run); 400 TOO_MANY_PHOTOS, a bad list or photo, or no Idempotency-Key; 403 not an Administrator. The same key and body twice gives the first answer."""
        service.assert_may_change(who)
        key = request.headers.get(KEY_HEADER)
        if key is None:
            raise InvalidRequestException([(KEY_HEADER, "required")])
        scope = TenantScope.for_tenant(str(who.tenant_id), str(who.subject_id))

        async def act() -> dict:
            return await service.start(who, body.list_csv, [p.model_dump() for p in body.photos])

        payload, _ = await guard.run_once(scope, key, {"list": body.list_csv, "photos": [[p.name, len(p.image), p.image[-16:]] for p in body.photos]}, act)
        return NoStoreResponseUtil.apply(JSONResponse(payload, status_code=201))

    @router.get("/{job_id}")
    async def read_job(job_id: uuid.UUID, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method bulk_uploads_router.read_job  200 the job with its counts and the report rows (ID, name, result, reason code, hint); 403 not an Administrator; 404 not in the tenant."""
        return NoStoreResponseUtil.apply(JSONResponse(await service.job(who, job_id)))

    return router
