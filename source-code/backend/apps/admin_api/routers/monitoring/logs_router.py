"""
@file     apps/admin_api/routers/monitoring/logs_router.py
@module   Audit log
@description
  The audit log routes of the console: the checks of a time window, one check in detail and the CSV of a window.
  In plain words: a signed-in tenant Administrator or Viewer reads their own tenant's checks; the tenant is never a parameter; only the names from, to, outcome, call, group, key, check, cursor, limit and format are read.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN07-002, US-TEN07-003, US-TEN07-004
@subtask  ST-TEN07-002-BE-13
@contract C-TEN07-01, C-TEN07-02, C-TEN07-03
@owasp   A01 A03 A09 AC-SEC-TEN-14-01
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, Response

from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.audit import CheckLogQueryService, PolicyChangeQueryService
from libs.common import InvalidRequestException, Principal

PREFIX = "/admin/v1/logs"
NAMES = ("from", "to", "outcome", "call", "group", "key", "check", "kind", "search", "cursor", "limit", "format")


def build_logs_router(logs: CheckLogQueryService, principal_of: Callable[[Request], Awaitable[Principal]], policy_changes: PolicyChangeQueryService | None = None) -> APIRouter:
    """
    @class logs_router
    @story US-TEN07-002, US-TEN07-003, US-TEN07-004
    @subtask ST-TEN07-002-BE-13
    @contract C-TEN07-01, C-TEN07-02, C-TEN07-03
    @owasp A01 A03 A09 AC-SEC-TEN-14-01
    In plain words: both routes need a signed-in person; the service decides the role and takes the tenant from the session.
    @dependencies CheckLogQueryService
    Class RTM: US-TEN07-002 | ST-TEN07-002-BE-13 | C-TEN07-01 | A01 A03 A09
    """
    router = APIRouter(prefix=PREFIX, tags=["logs"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("")
    async def list_logs(request: Request, who: Principal = Depends(signed_in)) -> Response:  # noqa: B008
        """@method logs_router.list_logs  200 a page of checks, or the CSV of the window with `format=csv`; 400 a bad filter, cursor or format; 403 a platform person; 429 more than 10 exports a minute."""
        query = {name: request.query_params.get(name) for name in NAMES}
        fmt = query.pop("format")
        if fmt not in (None, "", "csv"):
            raise InvalidRequestException([("format", "invalid")])
        if fmt == "csv":
            text, name = await logs.export_csv(who, query)
            return NoStoreResponseUtil.apply(Response(text.encode("utf-8"), media_type="text/csv; charset=utf-8", headers={"Content-Disposition": f'attachment; filename="{name}"'}))
        return NoStoreResponseUtil.apply(JSONResponse(await logs.list_checks(who, query)))

    if policy_changes is not None:

        @router.get("/policy-changes")
        async def list_policy_changes(who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
            """@method logs_router.list_policy_changes  200 the policy changes of the tenant for twelve months, newest first; 403 a platform person."""
            return NoStoreResponseUtil.apply(JSONResponse(await policy_changes.list_changes(who)))

    @router.get("/{check_id}")
    async def read_log(check_id: str, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method logs_router.read_log  200 one check with its steps; 403 a platform person; 404 an unknown check or another tenant's."""
        return NoStoreResponseUtil.apply(JSONResponse(await logs.detail(who, check_id)))

    return router
