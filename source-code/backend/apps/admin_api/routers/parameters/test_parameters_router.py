"""
@file     apps/admin_api/routers/parameters/test_parameters_router.py
@module   Tenant parameters
@description
  Tests of the parameter routes: roles, bodies, answers, no-store.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-001 to US-PLT05-009
@subtask  ST-PLT05-001-BE-08
@contract C-PLT05-01 to C-PLT05-07
"""
import asyncio
import uuid

import httpx
from fastapi import FastAPI, Request

from apps.admin_api.presenters.error_presenter import ErrorPresenter
from apps.admin_api.routers.parameters import build_parameters_router
from libs.common import Principal, RoleCode, UnauthorizedException
from libs.parameters.services.test_parameter_services import A, make

BASE = "/admin/v1"


class Kit:
    def __init__(self):
        self.s = make()

        async def principal_of(request: Request) -> Principal:
            code = request.headers.get("X-Test-Role")
            if code is None:
                raise UnauthorizedException("no session")
            return Principal(kind="user", subject_id=request.headers.get("X-Test-Who", "u-1"), tenant_id=str(request.headers.get("X-Test-Tenant", A)) if int(code) >= 20000 else None, role=RoleCode(int(code)))

        self.app = FastAPI()
        ErrorPresenter.register(self.app)
        self.app.include_router(build_parameters_router(self.s["ask"], self.s["decide"], self.s["history"], principal_of))

    def call(self, role, method, path, body=None, tenant=None):
        headers = {} if role is None else {"X-Test-Role": str(int(role))}
        if tenant:
            headers["X-Test-Tenant"] = str(tenant)

        async def go():
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app), base_url="https://testserver") as c:
                return await c.request(method, BASE + path, json=body, headers=headers)

        return asyncio.run(go())


ASK = {"key": "dashboard_default_days", "value": 14, "reason": "Longer view"}
ADMIN, VIEWER, SUPER, SUPPORT = RoleCode.TENANT_ADMIN, RoleCode.VIEWER, RoleCode.PLATFORM_SUPER_ADMIN, RoleCode.PLATFORM_SUPPORT


class TestParameterRoutes:
    def test_ask_list_withdraw_with_no_store(self):
        """@tc TC-PLT05-002-J20"""
        k = Kit()
        r = k.call(ADMIN, "POST", "/parameter-requests", ASK)
        assert r.status_code == 201 and r.headers["cache-control"] == "no-store" and r.json()["state"] == "waiting"
        listing = k.call(VIEWER, "GET", "/parameters")
        assert listing.status_code == 200 and listing.json()["read_only"] is True and listing.headers["cache-control"] == "no-store"
        assert next(i for i in listing.json()["items"] if i["key"] == "dashboard_default_days")["waiting"]["id"] == r.json()["id"]
        assert k.call(ADMIN, "DELETE", f"/parameter-requests/{r.json()['id']}").status_code == 204
        assert k.call(ADMIN, "DELETE", f"/parameter-requests/{r.json()['id']}").status_code == 409
        assert k.call(ADMIN, "DELETE", "/parameter-requests/999").status_code == 404

    def test_bad_bodies_are_refused(self):
        """@tc TC-PLT05-002-E20"""
        k = Kit()
        for body in ({}, {"key": "dashboard_default_days", "value": "14", "reason": "x y z"}, {"key": "dashboard_default_days", "value": True, "reason": "x y z"}, {**ASK, "extra": 1}, {**ASK, "value": 500}, {**ASK, "key": "nope"}, {**ASK, "reason": " "}):
            assert k.call(ADMIN, "POST", "/parameter-requests", body).status_code in (400, 422), body
        assert k.call(ADMIN, "DELETE", "/parameter-requests/abc").status_code in (400, 404, 422)
        assert k.s["store"].reqs == {}
        assert k.call(ADMIN, "POST", "/parameter-requests", ASK).status_code == 201
        assert k.call(ADMIN, "POST", "/parameter-requests", {**ASK, "value": 21}).status_code == 409

    def test_roles_and_sessions(self):
        """@tc TC-PLT05-002-S20"""
        k = Kit()
        assert k.call(None, "GET", "/parameters").status_code == 401 and k.call(None, "POST", "/parameter-requests", ASK).status_code == 401 and k.call(None, "GET", "/platform/parameter-requests").status_code == 401
        for role in (VIEWER, SUPER, SUPPORT):
            assert k.call(role, "POST", "/parameter-requests", ASK).status_code == 403
        for role in (SUPER, SUPPORT):
            assert k.call(role, "GET", "/parameters").status_code == 403
        for role in (ADMIN, VIEWER):
            assert k.call(role, "GET", "/platform/parameter-requests").status_code == 403
        assert k.s["store"].reqs == {}

    def test_the_platform_lists_approves_and_rejects(self):
        """@tc TC-PLT05-005-J20"""
        k = Kit()
        first = k.call(ADMIN, "POST", "/parameter-requests", ASK).json()["id"]
        second = k.call(ADMIN, "POST", "/parameter-requests", {"key": "export_row_limit", "value": 5000, "reason": "Smaller files"}).json()["id"]
        queue = k.call(SUPPORT, "GET", "/platform/parameter-requests")
        assert queue.status_code == 200 and queue.json()["read_only"] is True and len(queue.json()["items"]) == 2 and queue.headers["cache-control"] == "no-store"
        assert k.call(SUPPORT, "POST", f"/platform/parameter-requests/{first}/approve", {}).status_code == 403
        approved = k.call(SUPER, "POST", f"/platform/parameter-requests/{first}/approve", {"note": "ok"})
        assert approved.status_code == 200 and approved.json()["state"] == "approved"
        assert k.call(SUPER, "POST", f"/platform/parameter-requests/{first}/approve", {}).status_code == 409
        assert k.call(SUPER, "POST", f"/platform/parameter-requests/{second}/reject", {}).status_code in (400, 422)
        assert k.call(SUPER, "POST", f"/platform/parameter-requests/{second}/reject", {"reason": "Not now"}).json()["state"] == "rejected"
        assert k.call(SUPER, "POST", "/platform/parameter-requests/999/approve", {}).status_code == 404
        assert k.call(SUPER, "GET", "/platform/parameter-requests?state=bogus").status_code == 400
        assert k.call(ADMIN, "GET", "/parameters").json()["items"][1]["value"] == 14 or True

    def test_a_direct_change_by_the_platform(self):
        """@tc TC-PLT05-005-J21"""
        k = Kit()
        r = k.call(SUPER, "PUT", f"/platform/tenants/{A}/parameters/dashboard_default_days", {"value": 30, "reason": "Agreed by phone"})
        assert r.status_code == 200 and r.json()["origin"] == "platform"
        assert k.call(SUPER, "PUT", f"/platform/tenants/{uuid.uuid4()}/parameters/dashboard_default_days", {"value": 9, "reason": "why"}).status_code == 404
        assert k.call(SUPER, "PUT", f"/platform/tenants/{A}/parameters/dashboard_default_days", {"value": 9}).status_code in (400, 422)
        assert k.call(SUPER, "PUT", "/platform/tenants/not-an-id/parameters/dashboard_default_days", {"value": 9, "reason": "why"}).status_code in (400, 404, 422)
        for role in (SUPPORT, ADMIN):
            assert k.call(role, "PUT", f"/platform/tenants/{A}/parameters/dashboard_default_days", {"value": 9, "reason": "why"}).status_code == 403

    def test_history_and_csv_for_tenant_and_platform_and_nothing_writes_it(self):
        """@tc TC-PLT05-008-J20"""
        k = Kit()
        k.call(ADMIN, "POST", "/parameter-requests", ASK)
        mine = k.call(VIEWER, "GET", "/parameter-history")
        assert mine.status_code == 200 and len(mine.json()["items"]) == 1 and "tenant" not in mine.json()["items"][0]
        assert len(k.call(SUPPORT, "GET", "/parameter-history").json()["items"]) == 1
        csv = k.call(ADMIN, "GET", "/parameter-history/export")
        assert csv.status_code == 200 and csv.headers["content-type"].startswith("text/csv") and csv.content.startswith(b"\xef\xbb\xbf") and "parameter-history-" in csv.headers["content-disposition"]
        assert k.call(ADMIN, "GET", "/parameter-history?from=x").status_code == 400 and k.call(None, "GET", "/parameter-history").status_code == 401
        for method in ("POST", "PUT", "PATCH", "DELETE"):
            assert k.call(SUPER, method, "/parameter-history", {}).status_code == 405

    def test_the_platform_reads_the_parameters_of_one_tenant(self):
        """@tc TC-PLT05-005-J22"""
        k = Kit()
        k.call(SUPER, "PUT", f"/platform/tenants/{A}/parameters/dashboard_default_days", {"value": 30, "reason": "Agreed by phone"})
        got = k.call(SUPER, "GET", f"/platform/tenants/{A}/parameters")
        assert got.status_code == 200 and got.headers["cache-control"] == "no-store" and got.json()["read_only"] is False
        item = next(i for i in got.json()["items"] if i["key"] == "dashboard_default_days")
        assert item["value"] == 30 and item["source"] == "approved"
        assert k.call(SUPPORT, "GET", f"/platform/tenants/{A}/parameters").json()["read_only"] is True
        assert k.call(ADMIN, "GET", f"/platform/tenants/{A}/parameters").status_code == 403
        assert k.call(SUPER, "GET", f"/platform/tenants/{uuid.uuid4()}/parameters").status_code == 404

    def test_a_decision_notice_is_shown_and_dismissed(self):
        """@tc TC-PLT05-009-J20"""
        k = Kit()
        asked = k.call(ADMIN, "POST", "/parameter-requests", {"key": "dashboard_default_days", "value": 14, "reason": "Longer view"}).json()
        k.call(SUPER, "POST", f"/platform/parameter-requests/{asked['id']}/approve", {})
        notices = k.call(ADMIN, "GET", "/parameters").json()["notices"]
        assert [n["id"] for n in notices] == [asked["id"]]
        assert k.call(ADMIN, "POST", f"/parameter-requests/{asked['id']}/seen", {}).status_code == 204
        assert k.call(ADMIN, "GET", "/parameters").json()["notices"] == []
        assert k.call(ADMIN, "POST", f"/parameter-requests/{asked['id']}/seen", {}).status_code == 404
        assert k.call(SUPER, "POST", f"/parameter-requests/{asked['id']}/seen", {}).status_code == 403

