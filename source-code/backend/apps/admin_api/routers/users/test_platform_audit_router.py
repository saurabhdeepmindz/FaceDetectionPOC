"""
@file     apps/admin_api/routers/users/test_platform_audit_router.py
@module   Admin API
@description
  Tests of the route that reads the platform administrator action log.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT04-007
@subtask  ST-PLT04-007-BE-06
@contract C-PLT04-07
@owasp   A01 A09 AC-SEC-PLT-08-01
"""
import asyncio
import uuid
from datetime import UTC, datetime

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.users import build_platform_audit_router
from libs.audit import PlatformAuditEntry, PlatformAuditReadService
from libs.common import FakeClock, Principal, UnauthorizedException

NOW = datetime(2026, 12, 8, 9, tzinfo=UTC)


class Unit:
    async def run(self, scope, steps):
        return [await s(None) for s in steps]


class Repo:
    async def entries(self, start, end, before_id, limit):
        return [PlatformAuditEntry(1, NOW, "root@dm.example", "admin_action", "unlocked", "v1@abc.example", None, "ok", None)]


def call(role, path="/admin/v1/platform-audit", method="GET"):
    app = FastAPI()
    ErrorPresenter.register(app)

    async def principal_of(request: Request) -> Principal:
        if role is None:
            raise UnauthorizedException()
        return Principal(kind="user", subject_id=str(uuid.uuid4()), tenant_id=None, role=role)

    app.include_router(build_platform_audit_router(PlatformAuditReadService(Unit(), lambda s: Repo(), FakeClock(NOW)), principal_of))

    async def go():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://t") as c:
            return await c.request(method, path)
    return asyncio.run(go())


class TestPlatformAuditRouter:
    def test_a_super_administrator_reads_a_page_with_no_store(self):
        """@tc TC-PLT04-007-J15"""
        r = call(10001)
        assert r.status_code == 200 and r.headers["cache-control"] == "no-store"
        assert r.json()["items"][0]["action"] == "unlocked" and r.json()["next_before"] is None

    def test_support_reads_and_tenant_people_are_403_and_no_session_is_401(self):
        """@tc TC-PLT04-007-S11"""
        assert [call(role).status_code for role in (10002, 20001, 20002)] == [200, 403, 403]
        assert call(None).status_code == 401

    def test_a_bad_filter_is_400(self):
        """@tc TC-PLT04-007-J16"""
        assert call(10001, "/admin/v1/platform-audit?limit=0").status_code == 400

    def test_no_route_changes_or_deletes_an_entry(self):
        """@tc TC-PLT04-007-S12"""
        assert [call(10001, method=m).status_code for m in ("POST", "PUT", "PATCH", "DELETE")] == [405, 405, 405, 405]
        assert call(10001, "/admin/v1/platform-audit/1", "DELETE").status_code == 404
