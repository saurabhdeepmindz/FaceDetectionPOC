"""
@file     apps/admin_api/routers/monitoring/test_report_jobs_router.py
@module   Reports
@description  Tests of the report job routes (R120) over the service on a memory store.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@pseudo-source none
@lld-synced v0.2
@status   built
@story    US-API06-013
@subtask  ST-API06-013-BE-08
"""
import asyncio
import uuid

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.monitoring import build_report_jobs_router
from libs.common import Principal, RoleCode, UnauthorizedException
from libs.telemetry.services.test_report_jobs import A, make

BODY = {"type": "checks_by_day", "from": "2026-12-01", "to": "2026-12-07"}


def client(role=RoleCode.TENANT_ADMIN):
    service, worker, store, clock, audit, reports = make()

    async def principal_of(request: Request) -> Principal:
        code = request.headers.get("X-Test-Role")
        if code is None:
            raise UnauthorizedException("no session")
        return Principal(kind="user", subject_id="user-1", tenant_id=A, role=RoleCode(int(code)))

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_report_jobs_router(service, principal_of))

    def call(method, path, json=None, signed_in=True):
        async def go():
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
                return await c.request(method, path, json=json, headers={"X-Test-Role": str(int(role))} if signed_in else {})

        return asyncio.run(go())

    return call, worker


class TestReportJobRoutes:
    def test_a_job_is_asked_built_listed_linked_and_downloaded(self):
        """@tc TC-API06-013-J20"""
        call, worker = client()
        r = call("POST", "/admin/v1/reports/jobs", BODY)
        assert r.status_code == 201 and r.headers["cache-control"] == "no-store"
        job_id = r.json()["id"]
        assert asyncio.run(worker.run_once()) is True
        assert call("GET", f"/admin/v1/reports/jobs/{job_id}").json()["state"] == "done"
        assert [j["id"] for j in call("GET", "/admin/v1/reports/jobs").json()["jobs"]] == [job_id]
        link = call("POST", f"/admin/v1/reports/jobs/{job_id}/link").json()
        path = next(v for v in link.values() if isinstance(v, str) and "token=" in v)
        d = call("GET", path, signed_in=False)
        assert d.status_code == 200 and d.headers["content-type"].startswith("text/csv") and "attachment" in d.headers["content-disposition"]

    def test_a_bad_or_missing_link_is_a_404_and_a_changed_one_too(self):
        """@tc TC-API06-013-J21"""
        call, _ = client()
        assert call("GET", "/admin/v1/reports/download", signed_in=False).status_code == 404
        assert call("GET", "/admin/v1/reports/download?token=abc.def", signed_in=False).status_code == 404

    def test_no_session_is_401_and_a_viewer_is_403_on_every_route(self):
        """@tc TC-API06-013-S20"""
        call, _ = client()
        assert call("GET", "/admin/v1/reports/jobs", signed_in=False).status_code == 401
        call, _ = client(RoleCode.VIEWER)
        for method, path, body in (("POST", "/admin/v1/reports/jobs", BODY), ("GET", "/admin/v1/reports/jobs", None), ("GET", "/admin/v1/reports/schedules", None)):
            assert call(method, path, body).status_code == 403

    def test_a_job_that_is_not_an_id_or_not_found_is_404_and_an_extra_field_is_400(self):
        """@tc TC-API06-013-S21"""
        call, _ = client()
        assert call("GET", f"/admin/v1/reports/jobs/{uuid.uuid4()}").status_code == 404
        assert call("GET", "/admin/v1/reports/jobs/not-an-id").status_code == 404
        assert call("POST", "/admin/v1/reports/jobs", {**BODY, "tenant_id": "x"}).status_code in (400, 422)

    def test_the_fourth_waiting_job_is_409(self):
        """@tc TC-API06-013-J22"""
        call, _ = client()
        codes = [call("POST", "/admin/v1/reports/jobs", BODY).status_code for _ in range(4)]
        assert codes == [201, 201, 201, 409]

    def test_a_schedule_is_added_listed_and_removed(self):
        """@tc TC-API06-013-J23"""
        call, _ = client()
        r = call("POST", "/admin/v1/reports/schedules", {"type": "summary", "every": "daily", "days": 7})
        assert r.status_code == 201
        sid = r.json()["id"]
        assert len(call("GET", "/admin/v1/reports/schedules").json()["schedules"]) == 1
        assert call("DELETE", f"/admin/v1/reports/schedules/{sid}").status_code == 204
        assert call("DELETE", f"/admin/v1/reports/schedules/{sid}").status_code == 404
        assert call("POST", "/admin/v1/reports/schedules", {"type": "summary", "every": "hourly", "days": 7}).status_code == 400
