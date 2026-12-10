"""
@file     apps/admin_api/routers/devices/test_devices_router.py
@module   Device registry
@description  Tests of the device routes, including the public pairing route.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-003, US-API10-004
@subtask  ST-API10-003-BE-07
@contract C-API10-03, C-API10-04
"""
import asyncio
import uuid

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.devices import build_devices_router
from libs.common import Principal, RoleCode, UnauthorizedException
from libs.devices import DevicePairingService, DeviceService
from libs.devices.services.test_device_services import NOW, Audit, FakeClock, Store, Unit

TENANT = str(uuid.uuid4())


def make_app():
    clock = FakeClock(NOW)
    store, audit, unit = Store(clock), Audit(), Unit()

    async def principal_of(request: Request) -> Principal:
        code = request.headers.get("X-Test-Role")
        if code is None:
            raise UnauthorizedException("no session")
        return Principal(kind="user", subject_id="u-1", tenant_id=TENANT if int(code) >= 20000 else None, role=RoleCode(int(code)))

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_devices_router(DeviceService(unit, store, audit, clock), DevicePairingService(unit, store, audit, clock), principal_of))
    return app, store, audit


def run(app, steps):
    async def go():
        out = []
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
            for method, path, role, body in steps:
                out.append(await c.request(method, path, json=body, headers={} if role is None else {"X-Test-Role": str(int(role))}))
        return out

    return asyncio.run(go())


ADMIN, VIEWER, SUPER = RoleCode.TENANT_ADMIN, RoleCode.VIEWER, RoleCode.PLATFORM_SUPER_ADMIN
P = "/admin/v1/devices"


class TestDeviceRoutes:
    def test_the_journey_register_list_pair_rename_revoke(self):
        """@tc TC-API10-003-J01"""
        app, _, _ = make_app()
        made = run(app, [("POST", P, ADMIN, {"name": "Front desk", "type": "usb_camera"})])[0]
        assert made.status_code == 201 and made.headers["cache-control"] == "no-store"
        d = made.json()
        paired, listed, renamed, revoked = run(app, [
            ("POST", P + "/pair", None, {"code": d["pairing_code"]}),
            ("GET", P, VIEWER, None),
            ("POST", f"{P}/{d['id']}/rename", ADMIN, {"name": "Gate"}),
            ("POST", f"{P}/{d['id']}/revoke", ADMIN, None),
        ])
        assert paired.status_code == 200 and paired.headers["cache-control"] == "no-store" and paired.json()["device_key"].startswith("fdd_")
        assert listed.json()["items"][0]["status"] == "active" and listed.json()["read_only"] is True and len(listed.json()["types"]) == 4
        assert renamed.json()["name"] == "Gate" and revoked.json()["status"] == "revoked"

    def test_pairing_needs_no_session_and_refuses_a_wrong_code_with_400(self):
        """@tc TC-API10-004-J01"""
        app, _, _ = make_app()
        r = run(app, [("POST", P + "/pair", None, {"code": "ABCD-2345"}), ("POST", P + "/pair", None, {"code": "x", "extra": 1})])
        assert r[0].status_code == 400 and r[1].status_code == 400

    def test_sessions_and_roles(self):
        """@tc TC-API10-003-S04"""
        app, _, _ = make_app()
        body = {"name": "Front desk", "type": "usb_camera"}
        r = run(app, [("GET", P, None, None), ("GET", P, SUPER, None), ("POST", P, VIEWER, body), ("POST", P, SUPER, body), ("POST", P + "/" + str(uuid.uuid4()) + "/revoke", ADMIN, None), ("POST", P, ADMIN, {"name": "x"})])
        assert [x.status_code for x in r] == [401, 403, 403, 403, 404, 400]

    def test_the_new_code_route_and_a_conflict(self):
        """@tc TC-API10-003-J02"""
        app, _, _ = make_app()
        d = run(app, [("POST", P, ADMIN, {"name": "Front desk", "type": "ip_camera"})])[0].json()
        again = run(app, [("POST", f"{P}/{d['id']}/pairing-code", ADMIN, None)])[0]
        assert again.status_code == 200 and again.json()["pairing_code"] != d["pairing_code"]
        run(app, [("POST", f"{P}/{d['id']}/revoke", ADMIN, None)])
        assert run(app, [("POST", f"{P}/{d['id']}/pairing-code", ADMIN, None)])[0].status_code == 409

    def test_the_limit_route_sets_removes_and_refuses(self):
        """@tc TC-API10-008-J01"""
        app, _, _ = make_app()
        d = run(app, [("POST", P, ADMIN, {"name": "Front desk", "type": "ip_camera"})])[0].json()
        path = f"{P}/{d['id']}/limit"
        r = run(app, [("POST", path, ADMIN, {"limit": 90}), ("POST", path, ADMIN, {"limit": None}), ("POST", path, ADMIN, {"limit": 0}), ("POST", path, ADMIN, {"limit": "9"}),
                      ("POST", path, ADMIN, {}), ("POST", path, VIEWER, {"limit": 90}), ("POST", path, None, {"limit": 90}), ("POST", f"{P}/{uuid.uuid4()}/limit", ADMIN, {"limit": 90})])
        assert [x.status_code for x in r] == [200, 200, 400, 400, 400, 403, 401, 404]
        assert r[0].json()["rate_limit_per_minute"] == 90 and r[1].json()["rate_limit_per_minute"] is None
