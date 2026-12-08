"""
@file     apps/admin_api/routers/auth/reset_requests_router.py
@module   Admin API
@description
  The reset request and approval routes.
  In plain words: `POST /admin/v1/auth/reset-requests` (public, limited by source, same 202 answer for every username) and `POST /admin/v1/auth/reset-requests/{request_id}/approve` (needs a session; rule L-D3 is checked in the service; Idempotency-Key required).
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-01
@contract C-LGN01-10, C-LGN01-11
@owasp   A01 A07 AC-SEC-LGN-01-10
"""
import uuid
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from pydantic import ValidationError

from apps.admin_api.schemas.auth.approve_reset_schema import ApproveResetSchema
from apps.admin_api.schemas.auth.reset_request_schema import ResetRequestSchema
from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.accounts import AccountUnlockService, ResetApprovalService, ResetListService, ResetRequestService
from libs.common import InvalidRequestException, Principal, TenantScope
from libs.database import IdempotencyGuard

PREFIX = "/admin/v1/auth/reset-requests"
KEY_HEADER = "Idempotency-Key"


def build_reset_requests_router(requests: ResetRequestService, approvals: ResetApprovalService, principal_of: Callable[[Request], Awaitable[Principal]],
                                guard: IdempotencyGuard, listing: ResetListService | None = None, unlocker: AccountUnlockService | None = None) -> APIRouter:
    """
    @class reset_requests_router
    @story US-LGN01-010, US-LGN01-011
    @subtask ST-LGN01-010-BE-01, ST-LGN01-011-BE-01
    @contract C-LGN01-10, C-LGN01-11
    @owasp A01 A07 AC-SEC-LGN-01-10
    In plain words: the request route answers 202 `{accepted: true}` for every username and is limited by the caller's address (429 past the limit). The approve route
    needs a signed-in person, an Idempotency-Key and a request id; `GET` lists the open requests the caller may approve; the same key twice gives the first answer and one link. Nothing is cached by a browser.
    @dependencies ResetRequestService, ResetApprovalService, IdempotencyGuard
    Class RTM: US-LGN01-010, US-LGN01-011 | ST-LGN01-010-BE-01, ST-LGN01-011-BE-01 | C-LGN01-10, C-LGN01-11 | A01 A07 AC-SEC-LGN-01-10
    """
    router = APIRouter(prefix=PREFIX, tags=["auth"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.post("", status_code=202)
    async def ask_for_reset(body: ResetRequestSchema, request: Request) -> JSONResponse:
        """@method reset_requests_router.ask_for_reset  202 `{accepted: true}`, the same for a known and an unknown username."""
        source = request.client.host if request.client else "unknown"
        return NoStoreResponseUtil.apply(JSONResponse(await requests.request(body.username, body.kind, source), status_code=202))

    if listing is not None:
        @router.get("")
        async def open_requests(approver: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method reset_requests_router.open_requests  200 `{items: [...]}`: the open requests this person may approve (rule L-D3); empty for anyone who may approve none."""
            return NoStoreResponseUtil.apply(JSONResponse({"items": await listing.list_for(approver)}))

    @router.post("/{request_id}/approve")
    async def approve(request_id: uuid.UUID, request: Request, approver: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method reset_requests_router.approve  200 `{approved: true}`; 403 not the named approver; 404 unknown; 409 already decided; 503 mail did not go."""
        key = request.headers.get(KEY_HEADER)
        if key is None:
            raise InvalidRequestException([(KEY_HEADER, "required")])
        try:
            values = ApproveResetSchema(request_id=request_id, idempotency_key=key)
        except ValidationError:
            raise InvalidRequestException([(KEY_HEADER, "invalid")]) from None

        async def act() -> dict:
            return await approvals.approve(approver, values.request_id)

        payload, _ = await guard.run_once(TenantScope.platform_wide(approver.subject_id), values.idempotency_key, {"request_id": str(values.request_id)}, act)
        return NoStoreResponseUtil.apply(JSONResponse(payload))

    if unlocker is not None:
        @router.post("/{request_id}/unlock")
        async def unlock(request_id: uuid.UUID, approver: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method reset_requests_router.unlock  200 `{unlocked: true}`; 403 not the named approver (audited); 404 unknown request. Repeating it changes nothing."""
            return NoStoreResponseUtil.apply(JSONResponse(await unlocker.unlock(approver, request_id)))

    return router
