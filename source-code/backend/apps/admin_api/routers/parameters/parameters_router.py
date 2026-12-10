"""
@file     apps/admin_api/routers/parameters/parameters_router.py
@module   Tenant parameters
@description
  The routes of the tenant parameters.
  In plain words: the tenant side asks and reads, the platform side lists, approves, rejects and sets; every route needs a signed-in person and the service decides the role and takes the tenant from the session.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-001 to US-PLT05-009
@subtask  ST-PLT05-001-BE-06
@contract C-PLT05-01 to C-PLT05-07
@owasp   A01 A03 A09 AC-SEC-PLT05-002
"""
import uuid
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, Response

from apps.admin_api.schemas.parameters.parameter_schema import (
    ParameterApproveSchema,
    ParameterAskSchema,
    ParameterRejectSchema,
    ParameterSetSchema,
)
from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.common import Principal
from libs.parameters import (
    ParameterDecisionService,
    ParameterHistoryService,
    ParameterRequestService,
)

PREFIX = "/admin/v1"
NAMES = ("state", "tenant", "limit", "before", "from", "to", "key")


def build_parameters_router(requests: ParameterRequestService, decisions: ParameterDecisionService, history: ParameterHistoryService, principal_of: Callable[[Request], Awaitable[Principal]]) -> APIRouter:
    """
    @class parameters_router
    @story US-PLT05-001 to US-PLT05-009
    @subtask ST-PLT05-001-BE-06
    @contract C-PLT05-01 to C-PLT05-07
    @owasp A01 A03 A09 AC-SEC-PLT05-002
    In plain words: nothing here deletes or edits a history entry; a request id in a path is a whole number; the tenant of a tenant call is never a parameter.
    @dependencies ParameterRequestService, ParameterDecisionService, ParameterHistoryService
    Class RTM: US-PLT05-001 | ST-PLT05-001-BE-06 | C-PLT05-01 | A01 A03 A09
    """
    router = APIRouter(prefix=PREFIX, tags=["parameters"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    def query_of(request: Request) -> dict[str, str | None]:
        return {name: request.query_params.get(name) for name in NAMES}

    @router.get("/parameters")
    async def list_parameters(who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method parameters_router.list_parameters  200 each parameter with its range, the value in force, the waiting request and the last decision; 403 a platform person."""
        return NoStoreResponseUtil.apply(JSONResponse(await requests.view(who)))

    @router.post("/parameter-requests", status_code=201)
    async def ask(body: ParameterAskSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method parameters_router.ask  201 the waiting request; 400 an unknown key, a value outside the range or no change, a bad reason; 403 not an Administrator; 409 a request already waiting; 429."""
        return NoStoreResponseUtil.apply(JSONResponse(await requests.ask(who, body.model_dump()), status_code=201))

    @router.delete("/parameter-requests/{request_id}", status_code=204)
    async def withdraw(request_id: int, who: Principal = Depends(signed_in)) -> Response:  # noqa: B008
        """@method parameters_router.withdraw  204; 403; 404 not the own tenant's; 409 already decided."""
        await requests.withdraw(who, request_id)
        return NoStoreResponseUtil.apply(Response(status_code=204))

    @router.post("/parameter-requests/{request_id}/seen", status_code=204)
    async def dismiss(request_id: int, who: Principal = Depends(signed_in)) -> Response:  # noqa: B008
        """@method parameters_router.dismiss  204 the notice of the decision is dismissed; 403 not an Administrator; 404 not the person's own decided request or already dismissed."""
        await requests.dismiss(who, request_id)
        return NoStoreResponseUtil.apply(Response(status_code=204))

    @router.get("/parameter-history")
    async def read_history(request: Request, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method parameters_router.read_history  200 one page of requests with who, what, when and the decision; the own tenant for a tenant person, all tenants for a platform person; 400 a bad filter; 403."""
        return NoStoreResponseUtil.apply(JSONResponse(await history.read(who, query_of(request))))

    @router.get("/parameter-history/export")
    async def export_history(request: Request, who: Principal = Depends(signed_in)) -> Response:  # noqa: B008
        """@method parameters_router.export_history  200 the CSV of the same rows; 400; 403; 429 more than 20 a minute."""
        text, name = await history.export_csv(who, query_of(request))
        return NoStoreResponseUtil.apply(Response(text.encode("utf-8"), media_type="text/csv; charset=utf-8", headers={"Content-Disposition": f'attachment; filename="{name}"'}))

    @router.get("/platform/parameter-requests")
    async def queue(request: Request, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method parameters_router.queue  200 the requests of all tenants (waiting by default); a Support person reads with `read_only`; 400; 403 a tenant person."""
        return NoStoreResponseUtil.apply(JSONResponse(await decisions.queue(who, query_of(request))))

    @router.post("/platform/parameter-requests/{request_id}/approve")
    async def approve(request_id: int, body: ParameterApproveSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method parameters_router.approve  200 the approved request; 403 not a Super Administrator; 404; 409 already decided or the value no longer fits."""
        return NoStoreResponseUtil.apply(JSONResponse(await decisions.approve(who, request_id, body.note)))

    @router.post("/platform/parameter-requests/{request_id}/reject")
    async def reject(request_id: int, body: ParameterRejectSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method parameters_router.reject  200 the rejected request; 400 no reason; 403; 404; 409 already decided."""
        return NoStoreResponseUtil.apply(JSONResponse(await decisions.reject(who, request_id, body.reason)))

    @router.get("/platform/tenants/{tenant_id}/parameters")
    async def tenant_values(tenant_id: uuid.UUID, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method parameters_router.tenant_values  200 the parameters of one tenant with range, default and value in force; 403 a tenant person; 404 an unknown tenant."""
        return NoStoreResponseUtil.apply(JSONResponse(await decisions.tenant_values(who, tenant_id)))

    @router.put("/platform/tenants/{tenant_id}/parameters/{key}")
    async def set_direct(tenant_id: uuid.UUID, key: str, body: ParameterSetSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method parameters_router.set_direct  200 the platform request that was approved at once; 400; 403 not a Super Administrator; 404 an unknown tenant."""
        return NoStoreResponseUtil.apply(JSONResponse(await decisions.set_direct(who, tenant_id, key, body.value, body.reason)))

    return router
