"""
@file     apps/admin_api/routers/auth_settings/test_auth_settings_router.py
@module   Access control
@description
  Tests of the platform sign-in settings routes.
  In plain words: a Super Administrator reads and changes the two limits, Support only reads, a tenant person and a signed-out caller are refused, and a number out of range is 400.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-005
@subtask  ST-LGN01-005-BE-06
@contract C-LGN01-05
@owasp   A01 A05
"""
import asyncio

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.auth_settings import build_auth_settings_router
from libs.accounts import AuthSettingsAdminService, AuthSettingsService
from libs.audit import InMemoryAuditWriter
from libs.common import Principal, RoleCode, UnauthorizedException


class MemoryStore:
    def __init__(self):
        self.values = None

    async def read(self):
        return self.values

    async def write(self, values, actor="platform"):
        self.values = {**(self.values or {}), **values}


def make_app():
    store, audit = MemoryStore(), InMemoryAuditWriter()

    async def principal_of(request: Request) -> Principal:
        code = request.headers.get("X-Test-Role")
        if code is None:
            raise UnauthorizedException("no session")
        return Principal(kind="user", subject_id="u-1", tenant_id="t-1" if int(code) >= 20000 else None, role=RoleCode(int(code)))

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_auth_settings_router(AuthSettingsAdminService(AuthSettingsService(store, audit)), principal_of))
    return app, store, audit


def run(app, steps):
    async def go():
        out = []
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
            for method, role, body in steps:
                out.append(await c.request(method, "/admin/v1/platform/auth-settings", json=body, headers={} if role is None else {"X-Test-Role": str(int(role))}))
        return out

    return asyncio.run(go())


SUPER, SUPPORT, ADMIN = RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT, RoleCode.TENANT_ADMIN


class TestAuthSettingsRoutes:
    def test_read_change_and_read_again(self):
        """@tc TC-LGN01-005-J01"""
        app, store, audit = make_app()
        first, changed, support = run(app, [("GET", SUPER, None), ("PUT", SUPER, {"lock_limit": 8}), ("GET", SUPPORT, None)])
        assert first.headers["cache-control"] == "no-store" and [i["value"] for i in first.json()["items"]] == [5, 15] and first.json()["read_only"] is False
        assert changed.status_code == 200 and changed.json()["changed"] == ["lock_limit"] and store.values == {"lock_limit": 8}
        assert [i["value"] for i in support.json()["items"]] == [8, 15] and support.json()["read_only"] is True
        assert len(audit.entries) == 1

    def test_roles_sessions_and_bad_values(self):
        """@tc TC-LGN01-005-S01"""
        app, store, _ = make_app()
        r = run(app, [("GET", None, None), ("GET", ADMIN, None), ("PUT", SUPPORT, {"lock_limit": 8}), ("PUT", ADMIN, {"lock_limit": 8}), ("PUT", SUPER, {"lock_limit": 2}), ("PUT", SUPER, {"idle_minutes": 61}),
                      ("PUT", SUPER, {}), ("PUT", SUPER, {"lock_limit": "8"}), ("PUT", SUPER, {"other": 1})])
        assert [x.status_code for x in r] == [401, 403, 403, 403, 400, 400, 400, 400, 400] and store.values is None

    def test_the_same_value_again_changes_and_audits_nothing(self):
        """@tc TC-LGN01-005-F01"""
        app, _, audit = make_app()
        r = run(app, [("PUT", SUPER, {"idle_minutes": 30}), ("PUT", SUPER, {"idle_minutes": 30})])
        assert r[1].json()["changed"] == [] and len(audit.entries) == 1
