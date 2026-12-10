"""
@file     apps/admin_api/routers/devices/devices_router.py
@module   Device registry
@description
  The routes of the device registry.
  In plain words: a Tenant Administrator lists, registers, renames, revokes and re-codes devices; the one public route exchanges a pairing code for a device key.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-003, US-API10-004
@subtask  ST-API10-003-BE-07
@contract C-API10-03, C-API10-04
@owasp   A01 A02 A03 A07 A09
"""
from collections.abc import Awaitable, Callable

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from apps.admin_api.schemas.devices.device_schema import (
    DeviceLimitSchema,
    DevicePairSchema,
    DeviceRegisterSchema,
    DeviceRenameSchema,
)
from apps.admin_api.utils.no_store_response_util import NoStoreResponseUtil
from libs.common import Principal
from libs.devices import DevicePairingService, DeviceService

PREFIX = "/admin/v1/devices"


def build_devices_router(devices: DeviceService, pairing: DevicePairingService, principal_of: Callable[[Request], Awaitable[Principal]]) -> APIRouter:
    """
    @class devices_router
    @story US-API10-003, US-API10-004
    @subtask ST-API10-003-BE-07
    @contract C-API10-03, C-API10-04
    @owasp A01 A02 A03 A07 A09
    In plain words: every answer is no-store (a pairing code or a key must never be cached); the device id in a path is an id or 404; `POST /pair` is the only route without a session and it answers the same to every wrong code.
    @dependencies DeviceService, DevicePairingService
    Class RTM: US-API10-003 | ST-API10-003-BE-07 | C-API10-03 | A01 A02 A03 A07 A09
    """
    router = APIRouter(prefix=PREFIX, tags=["devices"])

    async def signed_in(request: Request) -> Principal:
        return await principal_of(request)

    signed_in.is_access_guard = True  # type: ignore[attr-defined]  # the route inventory reads this mark

    @router.post("/pair")
    async def pair(body: DevicePairSchema, request: Request) -> JSONResponse:
        """@method devices_router.pair  200 the device key (once) and the profile; 400 a code that is wrong, used or out of time; 429 too many tries."""
        return NoStoreResponseUtil.apply(JSONResponse(await pairing.pair(body.code, request.client.host if request.client else "unknown")))

    @router.get("")
    async def list_devices(who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method devices_router.list_devices  200 the devices of the tenant and the device types; 403 a platform person."""
        return NoStoreResponseUtil.apply(JSONResponse(await devices.list(who)))

    @router.post("", status_code=201)
    async def register(body: DeviceRegisterSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method devices_router.register  201 the pending device and its pairing code (once); 400 name or type; 403 not an Administrator; 409 most devices reached; 429."""
        return NoStoreResponseUtil.apply(JSONResponse(await devices.register(who, body.model_dump()), status_code=201))

    @router.post("/{device_id}/rename")
    async def rename(device_id: str, body: DeviceRenameSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method devices_router.rename  200 the device; 400 name; 403; 404."""
        return NoStoreResponseUtil.apply(JSONResponse(await devices.rename(who, device_id, body.name)))

    @router.post("/{device_id}/revoke")
    async def revoke(device_id: str, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method devices_router.revoke  200 the revoked device; 403; 404; 409 already revoked."""
        return NoStoreResponseUtil.apply(JSONResponse(await devices.revoke(who, device_id)))

    @router.post("/{device_id}/pairing-code")
    async def reissue(device_id: str, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method devices_router.reissue  200 the device and a new pairing code (once); 403; 404; 409 not a device that is waiting to be paired; 429."""
        return NoStoreResponseUtil.apply(JSONResponse(await devices.reissue(who, device_id)))

    @router.post("/{device_id}/limit")
    async def set_limit(device_id: str, body: DeviceLimitSchema, who: Principal = Depends(signed_in)) -> JSONResponse:  # noqa: B008
        """@method devices_router.set_limit  200 the device with its own requests a minute (null removes it); 400 a number outside 1 to 100000; 403; 404; 409 a revoked device."""
        return NoStoreResponseUtil.apply(JSONResponse(await devices.set_limit(who, device_id, body.limit)))

    return router
