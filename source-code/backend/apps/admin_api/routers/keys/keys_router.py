"""
@file     apps/admin_api/routers/keys/keys_router.py
@module   Admin API
@description
  The API key routes of the console.
  In plain words: `GET /admin/v1/keys` lists the tenant's keys; `POST /admin/v1/keys` makes one and returns the whole key once; `POST /admin/v1/keys/{key_id}/revoke` ends one. Only a tenant Administrator; nothing is cached by a browser.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN05-001, US-TEN05-002, US-TEN05-003
@subtask  ST-TEN05-001-BE-02
@contract C-TEN05-01
@owasp   A01 A02 AC-SEC-TEN-05-01
"""
import re
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from apps.admin_api.schemas.keys.key_create_schema import KeyCreateSchema
from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.api_keys import KeyConsoleService
from libs.common import InvalidRequestException, Principal

PREFIX = "/admin/v1/keys"
KEY_ID = re.compile(r"fdk_[A-Za-z0-9_-]{8,64}\Z", re.ASCII)


def build_keys_router(keys: KeyConsoleService, principal_of: Callable[[Request], Awaitable[Principal]]) -> APIRouter:
    """
    @class keys_router
    @story US-TEN05-001, US-TEN05-002, US-TEN05-003
    @subtask ST-TEN05-001-BE-02
    @contract C-TEN05-01
    @owasp A01 A02 AC-SEC-TEN-05-01
    In plain words: a signed-in person is needed for every route; the service decides the role and the tenant again; the key id in the path must have the shape of a key id.
    @dependencies KeyConsoleService
    Class RTM: US-TEN05-001, US-TEN05-002, US-TEN05-003 | ST-TEN05-001-BE-02 | C-TEN05-01 | A01 A02 AC-SEC-TEN-05-01
    """
    router = APIRouter(prefix=PREFIX, tags=["keys"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.get("")
    async def list_keys(who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method keys_router.list_keys  200 `{items}`: key id, name, scopes, state and times; never a key or a hash."""
        return NoStoreResponseUtil.apply(JSONResponse(await keys.list_keys(who)))

    @router.post("", status_code=201)
    async def create_key(body: KeyCreateSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method keys_router.create_key  201 `{key_id, key, label, scopes}`: the whole key, shown once; 400 a bad name or scope; 403 not a tenant Administrator."""
        return NoStoreResponseUtil.apply(JSONResponse(await keys.create(who, body.label, body.scopes), status_code=201))

    @router.post("/{key_id}/revoke")
    async def revoke_key(key_id: str, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method keys_router.revoke_key  200 `{revoked: true}`; 403 not a tenant Administrator, an unknown key or another tenant's key (one answer); 409 already revoked."""
        if KEY_ID.match(key_id) is None:
            raise InvalidRequestException([("key_id", "invalid")])
        return NoStoreResponseUtil.apply(JSONResponse(await keys.revoke(who, key_id)))

    return router
