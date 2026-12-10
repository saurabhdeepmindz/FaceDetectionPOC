"""
@file     apps/admin_api/routers/usage/test_usage_router.py
@module   Tenant usage
@description  Tests of the two usage routes.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN08-001, US-TEN08-002
@subtask  ST-TEN08-001-BE-05
"""
import asyncio
import uuid
from datetime import UTC, date, datetime

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.usage import build_usage_router
from libs.common import FakeClock, Principal, RoleCode, UnauthorizedException
from libs.usage import UsageQueryService
from libs.usage.services.test_usage_query_service import FakeRead, FakeUnit

TENANT = str(uuid.uuid4())


def kit(read=None):
    audits = []

    async def audit(a, tenant, event, details):
        audits.append((tenant, event, details))

    svc = UsageQueryService(FakeUnit(), read or FakeRead(300000, (507, 529), {date(2026, 12, 8): (500, 520)}), audit, FakeClock(datetime(2026, 12, 8, 10, tzinfo=UTC)))

    async def principal_of(request: Request) -> Principal:
        code = request.headers.get("X-Test-Role")
        if code is None:
            raise UnauthorizedException("no session")
        return Principal(kind="user", subject_id="u-1", tenant_id=request.headers.get("X-Test-Tenant", TENANT), role=RoleCode(int(code)))

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_usage_router(svc, principal_of))

    def call(path, role=RoleCode.TENANT_ADMIN, headers=None):
        async def go():
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
                h = {} if role is None else {"X-Test-Role": str(int(role))}
                return await c.get("/admin/v1/usage" + path, headers={**h, **(headers or {})})
        return asyncio.run(go())

    return call, audits


class TestUsageRoutes:
    def test_an_administrator_and_a_viewer_read_the_month_with_no_store(self):
        """@tc TC-TEN08-001-J01"""
        call, _ = kit()
        for role in (RoleCode.TENANT_ADMIN, RoleCode.VIEWER):
            r = call("", role)
            assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
            assert r.json()["checks_used"] == 507 and r.json()["days"][0]["day"] == "2026-12-08"

    def test_no_session_is_401_and_a_platform_person_403(self):
        """@tc TC-TEN08-001-S03"""
        call, _ = kit()
        assert call("", None).status_code == 401
        assert call("", RoleCode.PLATFORM_SUPER_ADMIN).status_code == 403
        assert call("/export?from=2026-12-01&to=2026-12-08&format=csv", RoleCode.PLATFORM_SUPPORT).status_code == 403

    def test_a_tenant_in_the_query_is_ignored_the_sessions_tenant_is_used(self):
        """@tc TC-TEN08-001-S04"""
        read = FakeRead()
        call, _ = kit(read)
        assert call(f"?tenant_id={uuid.uuid4()}").status_code == 200
        assert [str(t) for t in read.asked] == [TENANT]

    def test_a_bad_month_is_400(self):
        """@tc TC-TEN08-001-E02"""
        call, _ = kit()
        assert call("?month=2027-01").status_code == 400 and call("?month=x").status_code == 400

    def test_the_csv_is_an_attachment_audited_and_equals_the_page(self):
        """@tc TC-TEN08-002-J01"""
        call, audits = kit()
        r = call("/export?from=2026-12-01&to=2026-12-08&format=csv")
        assert r.status_code == 200 and r.headers["content-type"].startswith("text/csv") and r.headers["cache-control"] == "no-store"
        assert r.headers["content-disposition"] == 'attachment; filename="usage-2026-12-01-2026-12-08.csv"'
        assert r.text.splitlines()[:2] == ["day,checks,photos", "2026-12-08,500,520"]
        assert [a[1] for a in audits] == ["usage_exported"]

    def test_a_format_other_than_csv_or_a_bad_period_is_400_and_the_eleventh_in_a_minute_is_429(self):
        """@tc TC-TEN08-002-E03"""
        call, audits = kit()
        assert call("/export?from=2026-12-01&to=2026-12-08").status_code == 400
        assert call("/export?from=2026-12-01&to=2026-12-08&format=xlsx").status_code == 400
        assert call("/export?from=2026-12-09&to=2026-12-08&format=csv").status_code == 400 and audits == []
        for _ in range(10):
            assert call("/export?from=2026-12-01&to=2026-12-08&format=csv").status_code == 200
        r = call("/export?from=2026-12-01&to=2026-12-08&format=csv")
        assert r.status_code == 429 and "retry-after" in r.headers
