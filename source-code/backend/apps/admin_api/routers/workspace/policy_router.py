"""
@file     apps/admin_api/routers/workspace/policy_router.py
@module   Match policy
@description
  The policy routes of the console: read the tenant's four values and save them.
  In plain words: a signed-in tenant Administrator reads and saves their own tenant's values; the tenant is never a parameter.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-001, US-TEN06-002
@subtask  ST-TEN06-001-BE-10
@contract C-TEN06-01, C-TEN06-02
@owasp   A01 A03 A09 AC-SEC-TEN-13-01
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, Response

from apps.admin_api.schemas.policy.group_gate_limits_schema import GroupGateLimitsSchema
from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.common import Principal
from libs.policy import GroupGateLimitService, PolicyService

PREFIX = "/admin/v1/policy"


def build_policy_router(policy: PolicyService, principal_of: Callable[[Request], Awaitable[Principal]], groups: GroupGateLimitService | None = None) -> APIRouter:
    """
    @class policy_router
    @story US-TEN06-001
    @subtask ST-TEN06-001-BE-10
    @contract C-TEN06-01, C-TEN06-02
    @owasp A01 A03 A09 AC-SEC-TEN-13-01
    In plain words: the one route needs a signed-in person; the service decides the role and takes the tenant from the session.
    @dependencies PolicyService
    Class RTM: US-TEN06-001 | ST-TEN06-001-BE-10 | C-TEN06-01 | A01 A03 A09
    """
    router = APIRouter(prefix=PREFIX, tags=["policy"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("")
    async def read_policy(who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method policy_router.read_policy  200 the values, defaults, ranges and last change; 403 a Viewer or a platform person."""
        return NoStoreResponseUtil.apply(JSONResponse(await policy.read(who)))

    if groups is not None:  # R122: the gate limits of each group

        @router.get("/groups")
        async def list_group_limits(who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method policy_router.list_group_limits  200 the groups that set their own limits with the standard values and the platform ranges; 403 any role but tenant Administrator."""
            return NoStoreResponseUtil.apply(JSONResponse(await groups.list(who)))

        @router.put("/groups/{group_id}")
        async def save_group_limits(group_id: str, body: GroupGateLimitsSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method policy_router.save_group_limits  200 the saved limits and which changed; 400 a limit outside the platform range (the old values stay and the refusal is recorded), an unknown limit or a bad group id; 403 any role but tenant Administrator."""
            return NoStoreResponseUtil.apply(JSONResponse(await groups.save(who, group_id, body.limits)))

        @router.delete("/groups/{group_id}", status_code=204)
        async def reset_group_limits(group_id: str, who: Principal = Depends(signed_in)) -> Response:  # noqa: B008
            """@method policy_router.reset_group_limits  204 the group uses the standard values again; 403; 404 the group has no limits of its own."""
            await groups.reset(who, group_id)
            return NoStoreResponseUtil.apply(Response(status_code=204))

    return router
