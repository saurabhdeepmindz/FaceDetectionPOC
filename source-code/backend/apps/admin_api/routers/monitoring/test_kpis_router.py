"""
@file     apps/admin_api/routers/monitoring/test_kpis_router.py
@module   Tenant dashboard
@description  Tests of the dashboard routes.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-003, US-TEN01-004, US-TEN01-005
@subtask  ST-TEN01-003-BE-15
"""
import asyncio
import uuid

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.monitoring import build_kpis_router
from libs.common import Principal, RoleCode, UnauthorizedException
from libs.telemetry.services.test_dashboard_service import make


def call(role, path="/admin/v1/kpis"):
    service, _, audited = make()

    async def principal_of(request: Request) -> Principal:
        code = request.headers.get("X-Test-Role")
        if code is None:
            raise UnauthorizedException("no session")
        return Principal(kind="user", subject_id="u-1", tenant_id=str(uuid.uuid4()) if int(code) >= 20000 else None, role=RoleCode(int(code)))

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_kpis_router(service, principal_of))

    async def go():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
            return await c.get(path, headers={} if role is None else {"X-Test-Role": str(int(role))})

    return asyncio.run(go()), audited


class TestKpisRoutes:
    def test_both_tenant_roles_read_the_tiles_and_the_series_with_no_store(self):
        """@tc TC-TEN01-003-J01"""
        for role in (RoleCode.TENANT_ADMIN, RoleCode.VIEWER):
            r, _ = call(role)
            assert r.status_code == 200 and r.headers["cache-control"] == "no-store" and r.json()["tiles"]["checks"] == 90
            s, _ = call(role, "/admin/v1/kpis/series")
            assert s.status_code == 200 and s.json()["points"][0]["checks"] == 12

    def test_a_panel_csv_is_a_download_and_is_audited(self):
        """@tc TC-TEN01-005-J01"""
        r, audited = call(RoleCode.TENANT_ADMIN, "/admin/v1/kpis/series?format=csv&metric=reason")
        assert r.status_code == 200 and r.headers["content-type"].startswith("text/csv") and "attachment" in r.headers["content-disposition"] and r.content.startswith(b"\xef\xbb\xbf")
        assert len(audited) == 1

    def test_bad_input_no_session_and_platform_people(self):
        """@tc TC-TEN01-018-S01"""
        assert call(RoleCode.VIEWER, "/admin/v1/kpis?from=nope")[0].status_code == 400
        assert call(RoleCode.VIEWER, "/admin/v1/kpis/series?format=xml")[0].status_code == 400
        assert call(RoleCode.VIEWER, "/admin/v1/kpis/series?format=csv&metric=zzz")[0].status_code == 400
        assert call(None)[0].status_code == 401
        for role in (RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT):
            for path in ("/admin/v1/kpis", "/admin/v1/kpis/series", "/admin/v1/kpis/series?format=csv&metric=outcome"):
                assert call(role, path)[0].status_code == 403
