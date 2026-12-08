"""
@file     apps/admin_api/routers/sites/sites_router.py
@module   Admin API
@description
  The sites and groups routes of the console.
  In plain words: GET lists (an Administrator or a Viewer of the tenant); POST adds (needs an Idempotency-Key); PATCH renames or changes the state. Only an Administrator changes; nothing is cached by a browser.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN04-001, US-TEN04-002, US-TEN04-003, US-TEN04-004
@subtask  ST-TEN04-002-BE-02
@contract C-TEN04-01
@owasp   A01 A03 AC-SEC-TEN-11-01
"""
import re
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from apps.admin_api.schemas.sites.site_schema import SiteAddSchema, SiteChangeSchema
from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.common import InvalidRequestException, Principal, TenantScope
from libs.database import IdempotencyGuard
from libs.sites import SiteConsoleService

PREFIX = "/admin/v1/sites"
SITE_ID = re.compile(r"grp_[a-f0-9]{20}\Z", re.ASCII)
KEY_HEADER = "Idempotency-Key"


def build_sites_router(sites: SiteConsoleService, principal_of: Callable[[Request], Awaitable[Principal]], guard: IdempotencyGuard) -> APIRouter:
    """
    @class sites_router
    @story US-TEN04-001, US-TEN04-002, US-TEN04-003, US-TEN04-004
    @subtask ST-TEN04-002-BE-02
    @contract C-TEN04-01
    @owasp A01 A03 AC-SEC-TEN-11-01
    In plain words: a signed-in person is needed for every route; the service decides the role and the tenant again; the identifier in the path must have the shape of one before any lookup.
    @dependencies SiteConsoleService, IdempotencyGuard
    Class RTM: US-TEN04-001, US-TEN04-002, US-TEN04-003, US-TEN04-004 | ST-TEN04-002-BE-02 | C-TEN04-01 | A01 A03 AC-SEC-TEN-11-01
    """
    router = APIRouter(prefix=PREFIX, tags=["sites"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("")
    async def list_sites(state: str = "all", who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method sites_router.list_sites  200 `{items}` (identifier, name, state, employee count); 400 a state other than active, deactivated or all; 403 a platform person."""
        return NoStoreResponseUtil.apply(JSONResponse(await sites.list_sites(who, state)))

    @router.post("", status_code=201)
    async def add_site(body: SiteAddSchema, request: Request, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method sites_router.add_site  201 the new entry; 400 a bad name or no Idempotency-Key; 403 not an Administrator; 409 hint duplicate_name or too_many. The same key and body twice gives the first answer."""
        sites.assert_may_change(who)
        key = request.headers.get(KEY_HEADER)
        if key is None:
            raise InvalidRequestException([(KEY_HEADER, "required")])
        scope = TenantScope.for_tenant(str(who.tenant_id), str(who.subject_id))

        async def act() -> dict:
            return await sites.add(who, body.name)

        payload, _ = await guard.run_once(scope, key, body.model_dump(mode="json"), act)
        return NoStoreResponseUtil.apply(JSONResponse(payload, status_code=201))

    @router.patch("/{site_id}")
    async def change_site(site_id: str, body: SiteChangeSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method sites_router.change_site  200 the entry; 400 a bad identifier, name or state; 403 not an Administrator, an unknown entry or another tenant's (one answer); 409 hint duplicate_name or invalid_transition."""
        if SITE_ID.match(site_id) is None:
            raise InvalidRequestException([("site_id", "invalid")])
        done = await (sites.rename(who, site_id, body.name) if body.name is not None else sites.set_state(who, site_id, body.state))
        return NoStoreResponseUtil.apply(JSONResponse(done))

    return router
