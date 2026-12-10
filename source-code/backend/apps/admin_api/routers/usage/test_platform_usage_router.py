"""
@file     apps/admin_api/routers/usage/test_platform_usage_router.py
@module   Platform usage
@description  Tests of the platform side of the usage route.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-003, US-PLT03-004
@subtask  ST-PLT03-003-BE-12
"""
import asyncio
import uuid
from datetime import UTC, datetime

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.usage import build_usage_router
from libs.common import FakeClock, Principal, RoleCode, UnauthorizedException
from libs.usage import PlatformUsageService, UsageQueryService
from libs.usage.services.test_platform_usage_service import FakeRead
from libs.usage.services.test_usage_query_service import FakeRead as TenantRead
from libs.usage.services.test_usage_query_service import FakeUnit


def kit():
    audits = []

    async def audit(a, *args):
        audits.append(args)

    clock = FakeClock(datetime(2026, 12, 8, 10, tzinfo=UTC))
    tenant_side = UsageQueryService(FakeUnit(), TenantRead(), audit, clock)
    platform_side = PlatformUsageService(FakeUnit(), FakeRead(), audit, clock)

    async def principal_of(request: Request) -> Principal:
        code = request.headers.get("X-Test-Role")
        if code is None:
            raise UnauthorizedException("no session")
        return Principal(kind="user", subject_id="u-1", tenant_id=str(uuid.uuid4()) if int(code) >= 20000 else None, role=RoleCode(int(code)))

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_usage_router(tenant_side, principal_of, platform_side))

    def call(path, role):
        async def go():
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
                return await c.get("/admin/v1/usage" + path, headers={"X-Test-Role": str(int(role))})
        return asyncio.run(go())

    return call, audits


class TestPlatformUsageRoute:
    def test_both_platform_roles_read_the_report_and_a_tenant_role_still_gets_its_own_page(self):
        """@tc TC-PLT03-003-J01"""
        call, _ = kit()
        for role in (RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT):
            r = call("", role)
            assert r.status_code == 200 and r.headers["cache-control"] == "no-store" and r.json()["total"]["checks"] == 10 and "rows" in r.json()
        own = call("", RoleCode.TENANT_ADMIN)
        assert own.status_code == 200 and "days" in own.json() and "rows" not in own.json()

    def test_the_period_and_tenant_are_read_from_the_query_and_a_bad_one_is_400(self):
        """@tc TC-PLT03-003-J02"""
        call, _ = kit()
        assert call("?from=2026-10&to=2026-12", RoleCode.PLATFORM_SUPPORT).json()["from"] == "2026-10"
        for query in ("?from=2026-13", "?from=2026-12&to=2026-11", f"?tenant={uuid.uuid4()}", "?tenant=x", "?format=xlsx"):
            assert call(query, RoleCode.PLATFORM_SUPPORT).status_code == 400, query

    def test_the_csv_is_a_no_store_attachment_with_a_bom_and_is_audited(self):
        """@tc TC-PLT03-004-J01"""
        call, audits = kit()
        r = call("?format=csv&from=2026-10&to=2026-12", RoleCode.PLATFORM_SUPPORT)
        assert r.status_code == 200 and r.headers["content-type"].startswith("text/csv") and r.headers["cache-control"] == "no-store"
        assert r.headers["content-disposition"] == 'attachment; filename="platform-usage-2026-10-2026-12.csv"'
        assert r.content.startswith(b"\xef\xbb\xbfTenant,Code") and [a[0] for a in audits] == ["platform_usage_exported"]

    def test_the_eleventh_export_in_a_minute_is_429(self):
        """@tc TC-PLT03-004-J02"""
        call, _ = kit()
        for _ in range(10):
            assert call("?format=csv", RoleCode.PLATFORM_SUPPORT).status_code == 200
        r = call("?format=csv", RoleCode.PLATFORM_SUPPORT)
        assert r.status_code == 429 and "retry-after" in r.headers
