"""
@file     apps/admin_api/routers/workspace/test_policy_router.py
@module   Match policy
@description  Tests of the policy routes.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-001, US-TEN06-002, US-TEN06-003, US-TEN06-004
@subtask  ST-TEN06-002-BE-07
"""
import asyncio
import uuid

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.workspace import build_policy_router
from libs.common import Principal, RoleCode, UnauthorizedException
from libs.policy.services.test_policy_service import GOOD, make


def call(role, method="GET", body=None):
    service, repo, audit = make()

    async def principal_of(request: Request) -> Principal:
        code = request.headers.get("X-Test-Role")
        if code is None:
            raise UnauthorizedException("no session")
        return Principal(kind="user", subject_id="u-1", tenant_id=str(uuid.uuid4()) if int(code) >= 20000 else None, role=RoleCode(int(code)))

    app = FastAPI()
    ErrorPresenter.register(app)
    app.include_router(build_policy_router(service, principal_of))

    async def go():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="https://testserver") as c:
            return await c.request(method, "/admin/v1/policy", json=body, headers={} if role is None else {"X-Test-Role": str(int(role))})

    return asyncio.run(go()), repo, audit


class TestPolicyRoutes:
    def test_the_administrator_reads_with_no_store(self):
        """@tc TC-TEN06-001-J01"""
        r, _, _ = call(RoleCode.TENANT_ADMIN)
        assert r.status_code == 200 and r.headers["cache-control"] == "no-store" and r.json()["policy"]["match_threshold"] == 0.42

    def test_there_is_no_direct_save_any_more(self):
        """@tc TC-PLT05-020-J01 - strictness changes go through a request and an approval (R63)"""
        for role in (RoleCode.TENANT_ADMIN, RoleCode.VIEWER, RoleCode.PLATFORM_SUPER_ADMIN):
            r, repo, audit = call(role, "PUT", GOOD)
            assert r.status_code == 405 and repo.puts == [] and audit.rows == []

    def test_no_session_is_401_and_a_viewer_and_platform_people_are_403(self):
        """@tc TC-TEN06-001-S02"""
        assert call(None)[0].status_code == 401
        for role in (RoleCode.VIEWER, RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT):
            assert call(role)[0].status_code == 403
