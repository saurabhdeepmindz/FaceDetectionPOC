"""
@file     apps/admin_api/routers/usage/usage_router.py
@module   Tenant usage
@description
  The two usage routes of the console: the month with its days, and the CSV of a period.
  In plain words: a signed-in tenant Administrator or Viewer reads their own tenant's usage; the tenant is never a parameter; only the names month, from, to and format are read.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN08-001, US-TEN08-002
@subtask  ST-TEN08-001-BE-05
@contract C-TEN08-01, C-TEN08-02
@owasp   A01 A04 AC-SEC-TEN-15-01
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, Response

from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.common import InvalidRequestException, Principal, RoleCode
from libs.usage import PlatformUsageService, UsageQueryService

PREFIX = "/admin/v1/usage"


PLATFORM_ROLES = (int(RoleCode.PLATFORM_SUPER_ADMIN), int(RoleCode.PLATFORM_SUPPORT))


def _is_platform(who: Principal) -> bool:
    try:
        return int(who.role) in PLATFORM_ROLES  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return False


def build_usage_router(usage: UsageQueryService, principal_of: Callable[[Request], Awaitable[Principal]], platform: PlatformUsageService | None = None) -> APIRouter:
    """
    @class usage_router
    @story US-TEN08-001, US-TEN08-002
    @subtask ST-TEN08-001-BE-05
    @contract C-TEN08-01, C-TEN08-02
    @owasp A01 A04 AC-SEC-TEN-15-01
    In plain words: both routes need a signed-in person; the service decides the role and takes the tenant from the session.
    @dependencies UsageQueryService
    Class RTM: US-TEN08-001, US-TEN08-002 | ST-TEN08-001-BE-05 | C-TEN08-01, C-TEN08-02 | A01 A04 AC-SEC-TEN-15-01
    """
    router = APIRouter(prefix=PREFIX, tags=["usage"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("")
    async def read_usage(request: Request, month: str | None = None, who: Principal = Depends(signed_in)) -> Response:  # noqa: B008
        """@method usage_router.read_usage  200 the allowance, the month totals and the days newest first (tenant roles), or one row for each tenant with a total (platform roles; `from`, `to`, `tenant`, `format=csv`); 400 a bad month, period or tenant; 403 any other role; 429 more than 10 exports a minute."""
        if platform is not None and _is_platform(who):
            query = request.query_params
            if query.get("format") not in (None, "csv"):
                raise InvalidRequestException([("format", "invalid")])
            if query.get("format") == "csv":
                text, name = await platform.export_csv(who, query.get("from"), query.get("to"), query.get("tenant"))
                return NoStoreResponseUtil.apply(Response(text.encode("utf-8"), media_type="text/csv; charset=utf-8", headers={"Content-Disposition": f'attachment; filename="{name}"'}))
            return NoStoreResponseUtil.apply(JSONResponse(await platform.report(who, query.get("from"), query.get("to"), query.get("tenant"))))
        return NoStoreResponseUtil.apply(JSONResponse(await usage.report(who, month)))

    @router.get("/export")
    async def export_usage(request: Request, who: Principal = Depends(signed_in)) -> Response:  # noqa: B008
        """@method usage_router.export_usage  200 a CSV (day, checks, photos) for `from` to `to`; 400 a bad period or a format other than csv; 403 a platform person; 429 more than 10 a minute."""
        query = request.query_params
        if query.get("format") != "csv":
            raise InvalidRequestException([("format", "invalid")])
        text = await usage.export_csv(who, query.get("from"), query.get("to"))
        name = f"usage-{query.get('from')}-{query.get('to')}.csv"
        return NoStoreResponseUtil.apply(Response(text, media_type="text/csv", headers={"Content-Disposition": f'attachment; filename="{name}"'}))

    return router
