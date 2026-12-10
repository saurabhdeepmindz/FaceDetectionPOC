"""
@file     apps/admin_api/routers/monitoring/test_logs_router.py
@module   Audit log
@description  Tests of the audit log routes.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN07-002, US-TEN07-003, US-TEN07-004
@subtask  ST-TEN07-002-BE-13
"""
import asyncio
import uuid

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.monitoring import build_logs_router
from libs.audit import PolicyChange
from libs.audit.services.test_check_log_query_service import entry, make
from libs.audit.services.test_policy_change_query_service import make as make_policy
from libs.common import Principal, RoleCode, UnauthorizedException


def call(role, path="/admin/v1/logs", entries=None, changes=None):
    service, _, audited = make(entries if entries is not None else [entry(1, 5), entry(2, 1)])

    async def principal_of(request: Request) -> Principal:
        code = request.headers.get("X-Test-Role")
        if code is None:
            raise UnauthorizedException("no session")
        return Principal(kind="user", subject_id="u-1", tenant_id=str(uuid.uuid4()) if int(code) >= 20000 else None, role=RoleCode(int(code)))

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_logs_router(service, principal_of, make_policy(changes or [])[0]))

    async def go():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
            return await c.get(path, headers={} if role is None else {"X-Test-Role": str(int(role))})

    return asyncio.run(go()), audited


class TestLogsRoutes:
    def test_the_list_reads_with_no_store_for_both_tenant_roles(self):
        """@tc TC-TEN07-002-J01"""
        for role in (RoleCode.TENANT_ADMIN, RoleCode.VIEWER):
            r, _ = call(role)
            assert r.status_code == 200 and r.headers["cache-control"] == "no-store" and [x["check_id"] for x in r.json()["rows"]] == ["req-2", "req-1"]

    def test_the_detail_and_an_unknown_check(self):
        """@tc TC-TEN07-003-J01"""
        assert call(RoleCode.VIEWER, "/admin/v1/logs/req-1")[0].json()["steps"]["detect"] == 40.0
        assert call(RoleCode.VIEWER, "/admin/v1/logs/nope")[0].status_code == 404

    def test_csv_is_a_download_and_is_audited(self):
        """@tc TC-TEN07-004-J01"""
        r, audited = call(RoleCode.TENANT_ADMIN, "/admin/v1/logs?format=csv")
        assert r.status_code == 200 and r.headers["content-type"].startswith("text/csv") and "attachment" in r.headers["content-disposition"] and r.content.startswith(b"\xef\xbb\xbf")
        assert len(audited) == 1

    def test_bad_input_no_session_and_platform_people(self):
        """@tc TC-TEN07-002-S01"""
        assert call(RoleCode.VIEWER, "/admin/v1/logs?limit=0")[0].status_code == 400
        assert call(RoleCode.VIEWER, "/admin/v1/logs?format=xml")[0].status_code == 400
        assert call(None)[0].status_code == 401
        for role in (RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT):
            for path in ("/admin/v1/logs", "/admin/v1/logs/req-1", "/admin/v1/logs?format=csv"):
                assert call(role, path)[0].status_code == 403


class TestPolicyChangesRoute:
    def test_both_tenant_roles_read_the_changes_before_the_check_route_takes_the_name(self):
        """@tc TC-TEN06-004-J01"""
        from datetime import UTC, datetime
        rows = [PolicyChange(datetime(2026, 12, 8, tzinfo=UTC), "asha@example.com", "match_threshold", "0.6", "0.7")]
        for role in (RoleCode.TENANT_ADMIN, RoleCode.VIEWER):
            r, _ = call(role, "/admin/v1/logs/policy-changes", changes=rows)
            assert r.status_code == 200 and r.headers["cache-control"] == "no-store" and r.json()["items"][0]["field"] == "match_threshold"

    def test_no_session_and_platform_people_are_refused(self):
        """@tc TC-TEN06-004-S02"""
        assert call(None, "/admin/v1/logs/policy-changes")[0].status_code == 401
        for role in (RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT):
            assert call(role, "/admin/v1/logs/policy-changes")[0].status_code == 403
