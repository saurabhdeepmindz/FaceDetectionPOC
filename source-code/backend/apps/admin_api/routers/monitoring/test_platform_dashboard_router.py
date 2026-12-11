"""
@file     apps/admin_api/routers/monitoring/test_platform_dashboard_router.py
@module   Platform dashboard
@description
  Tests of the platform dashboard routes.
  In plain words: platform people read both routes with no-store; a tenant person gets 403; no session 401; a bad filter 400.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-020, US-PLT03-021
@subtask  ST-PLT03-020-BE-09
@tc       TC-PLT03-020-J01 TC-PLT03-020-S04
"""
import asyncio

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.monitoring import build_platform_dashboard_router
from libs.common import Principal, RoleCode, UnauthorizedException
from libs.telemetry.services.test_platform_dashboard_service import make


def call(role, path="/admin/v1/platform/dashboard"):
    service, _ = make()

    async def principal_of(request: Request) -> Principal:
        code = request.headers.get("X-Test-Role")
        if code is None:
            raise UnauthorizedException("no session")
        return Principal(kind="user", subject_id="u-1", tenant_id=None, role=RoleCode(int(code)))

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_platform_dashboard_router(service, principal_of))

    async def go():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
            return await c.get(path, headers={} if role is None else {"X-Test-Role": str(int(role))})

    return asyncio.run(go())


class TestPlatformDashboardRoutes:
    """
    @class TestPlatformDashboardRoutes
    @story US-PLT03-020, US-PLT03-021
    @subtask ST-PLT03-020-BE-09
    In plain words: the tests of the two platform dashboard routes.
    """

    def test_both_platform_roles_read_the_summary_and_the_series_with_no_store(self):
        """@tc TC-PLT03-020-J01"""
        for role in (RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT):
            r = call(role)
            assert r.status_code == 200 and r.headers["cache-control"] == "no-store" and r.json()["tiles"]["checks"] == 90
            s = call(role, "/admin/v1/platform/dashboard/series")
            assert s.status_code == 200 and s.json()["points"][0]["checks"] == 12

    def test_tenant_people_no_session_and_bad_filters(self):
        """@tc TC-PLT03-020-S04"""
        for role in (RoleCode.TENANT_ADMIN, RoleCode.VIEWER):
            for path in ("/admin/v1/platform/dashboard", "/admin/v1/platform/dashboard/series"):
                assert call(role, path).status_code == 403
        assert call(None).status_code == 401
        assert call(RoleCode.PLATFORM_SUPER_ADMIN, "/admin/v1/platform/dashboard?from=nope").status_code == 400
        assert call(RoleCode.PLATFORM_SUPER_ADMIN, "/admin/v1/platform/dashboard?tenant=zzz").status_code == 400
