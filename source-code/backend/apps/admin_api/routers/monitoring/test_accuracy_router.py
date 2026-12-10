"""
@file     apps/admin_api/routers/monitoring/test_accuracy_router.py
@module   Admin API
@description
  Tests of the routes of the Accuracy and Speed Dashboard.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-001, US-TEN10-004
@subtask  ST-TEN10-001-BE-14
@contract C-TEN10-01, C-TEN10-04
@owasp   A01 A03 AC-SEC-TEN-17-02
"""
import asyncio
import uuid

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.monitoring import build_accuracy_router
from libs.common import Principal, RoleCode, UnauthorizedException
from libs.telemetry.services.test_accuracy_dashboard_service import make

BASE = "/admin/v1/kpis"


def call(role, path, method="GET"):
    service, _, audited = make()

    async def principal_of(request: Request) -> Principal:
        code = request.headers.get("X-Test-Role")
        if code is None:
            raise UnauthorizedException("no session")
        return Principal(kind="user", subject_id="u-1", tenant_id=str(uuid.uuid4()) if int(code) >= 20000 else None, role=RoleCode(int(code)))

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_accuracy_router(service, principal_of))

    async def go():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
            return await c.request(method, path, headers={} if role is None else {"X-Test-Role": str(int(role))})

    return asyncio.run(go()), audited


class TestAccuracyRoutes:
    def test_both_tenant_roles_read_every_panel_with_no_store(self):
        """@tc TC-TEN10-001-J20"""
        for role in (RoleCode.TENANT_ADMIN, RoleCode.VIEWER):
            for path, key in (("/parameters", "parameters"), ("/evaluations", "threshold_curve"), ("/steps", "steps")):
                r, _ = call(role, BASE + path)
                assert r.status_code == 200 and r.headers["cache-control"] == "no-store" and key in r.json()

    def test_a_panel_csv_is_a_download_and_is_audited(self):
        """@tc TC-TEN10-004-J20"""
        r, audited = call(RoleCode.VIEWER, BASE + "/export?panel=parameters")
        assert r.status_code == 200 and r.headers["content-type"].startswith("text/csv") and "accuracy-parameters-" in r.headers["content-disposition"] and r.content.startswith(b"\xef\xbb\xbf")
        assert len(audited) == 1

    def test_bad_input_unknown_run_no_session_and_platform_people(self):
        """@tc TC-TEN10-001-S20"""
        assert call(RoleCode.VIEWER, BASE + "/export?panel=zzz")[0].status_code == 400
        assert call(RoleCode.VIEWER, BASE + "/parameters?run=abc")[0].status_code == 400
        assert call(RoleCode.VIEWER, BASE + "/parameters?run=99")[0].status_code == 404
        assert call(None, BASE + "/parameters")[0].status_code == 401
        for role in (RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT):
            for path in ("/parameters", "/evaluations", "/steps", "/export?panel=steps"):
                assert call(role, BASE + path)[0].status_code == 403

    def test_nothing_writes(self):
        """@tc TC-TEN10-001-S21"""
        for method in ("POST", "PUT", "PATCH", "DELETE"):
            for path in ("/parameters", "/evaluations", "/steps", "/export"):
                assert call(RoleCode.TENANT_ADMIN, BASE + path, method)[0].status_code == 405
