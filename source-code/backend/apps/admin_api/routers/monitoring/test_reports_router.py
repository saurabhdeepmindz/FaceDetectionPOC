"""
@file     apps/admin_api/routers/monitoring/test_reports_router.py
@module   Reports
@description  Tests of the report route.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API06-001
@subtask  ST-API06-001-BE-03
"""
import asyncio
import uuid
from datetime import UTC, datetime

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.monitoring import build_reports_router
from libs.common import FakeClock, Principal, RoleCode, UnauthorizedException
from libs.telemetry import ReportService
from libs.telemetry.services.test_dashboard_service import FakeRead, FakeUnit


def call(role, path="/admin/v1/reports?type=summary"):
    audited = []

    async def audit(who, tenant, event, details):
        audited.append(event)

    service = ReportService(FakeUnit(), FakeRead(), audit, FakeClock(datetime(2026, 12, 8, 10, tzinfo=UTC)))

    async def principal_of(request: Request) -> Principal:
        code = request.headers.get("X-Test-Role")
        if code is None:
            raise UnauthorizedException("no session")
        return Principal(kind="user", subject_id="u-1", tenant_id=str(uuid.uuid4()) if int(code) >= 20000 else None, role=RoleCode(int(code)))

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_reports_router(service, principal_of))

    async def go():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
            return await c.get(path, headers={} if role is None else {"X-Test-Role": str(int(role))})

    return asyncio.run(go()), audited


class TestReportsRoute:
    def test_the_tenant_administrator_downloads_a_csv_with_no_store_and_it_is_audited(self):
        """@tc TC-API06-001-J01"""
        r, audited = call(RoleCode.TENANT_ADMIN)
        assert r.status_code == 200 and r.headers["cache-control"] == "no-store" and r.headers["content-type"].startswith("text/csv")
        assert "attachment" in r.headers["content-disposition"] and r.content.startswith(b"\xef\xbb\xbf") and audited == ["report_downloaded"]

    def test_the_gate_choice_is_a_no_store_list_for_the_administrator_only(self):
        """@tc TC-API06-001-J03"""
        r, _ = call(RoleCode.TENANT_ADMIN, "/admin/v1/reports/gates")
        assert r.status_code == 200 and r.headers["cache-control"] == "no-store" and r.json()["gates"][0] == {"id": "grp_aaa", "name": "Main gate"}
        assert call(RoleCode.VIEWER, "/admin/v1/reports/gates")[0].status_code == 403 and call(None, "/admin/v1/reports/gates")[0].status_code == 401

    def test_bad_input_no_session_and_other_roles(self):
        """@tc TC-API06-001-J02"""
        assert call(RoleCode.TENANT_ADMIN, "/admin/v1/reports?type=zzz")[0].status_code == 400
        assert call(RoleCode.TENANT_ADMIN, "/admin/v1/reports")[0].status_code == 400
        assert call(None)[0].status_code == 401
        for role in (RoleCode.VIEWER, RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT):
            assert call(role)[0].status_code == 403
