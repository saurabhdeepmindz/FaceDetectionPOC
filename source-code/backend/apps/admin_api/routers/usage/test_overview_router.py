"""
@file     apps/admin_api/routers/usage/test_overview_router.py
@module   Platform overview
@description  Tests of the platform overview route.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-005, US-PLT03-013
@subtask  ST-PLT03-005-BE-07
"""
import asyncio
import uuid
from datetime import UTC, datetime

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.usage import build_overview_router
from libs.common import FakeClock, Principal, RoleCode, UnauthorizedException
from libs.usage import PlatformOverviewService
from libs.usage.services.test_platform_overview_service import FakeRead, row
from libs.usage.services.test_usage_query_service import FakeUnit


def call(role, rows=None):
    service = PlatformOverviewService(FakeUnit(), FakeRead(rows if rows is not None else [row("Alpha", 10, 12)]), FakeClock(datetime(2026, 12, 8, 10, tzinfo=UTC)))

    async def principal_of(request: Request) -> Principal:
        code = request.headers.get("X-Test-Role")
        if code is None:
            raise UnauthorizedException("no session")
        return Principal(kind="user", subject_id="u-1", tenant_id=str(uuid.uuid4()) if int(code) >= 20000 else None, role=RoleCode(int(code)))

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_overview_router(service, principal_of))

    async def go():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
            return await c.get("/admin/v1/overview", headers={} if role is None else {"X-Test-Role": str(int(role))})

    return asyncio.run(go())


class TestOverviewRoute:
    def test_both_platform_roles_read_it_with_no_store(self):
        """@tc TC-PLT03-005-J01"""
        for role in (RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT):
            r = call(role)
            assert r.status_code == 200 and r.headers["cache-control"] == "no-store" and r.json()["near_allowance"][0]["percent"] == 83

    def test_no_session_is_401_and_a_tenant_person_403(self):
        """@tc TC-PLT03-014-S01"""
        assert call(None).status_code == 401
        assert call(RoleCode.TENANT_ADMIN).status_code == 403 and call(RoleCode.VIEWER).status_code == 403

    def test_no_tenants_yet(self):
        """@tc TC-PLT03-007-J01"""
        assert call(RoleCode.PLATFORM_SUPPORT, []).json()["empty"] is True
