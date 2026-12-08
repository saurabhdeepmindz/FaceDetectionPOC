"""
@file     apps/admin_api/dependencies/test_session_dependency.py
@module   Access control
@description
  SessionDependency: reads the session cookie and makes one call to the access guard.
  In plain words: the route gets the signed-in user's principal, or the refusal the guard raised.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/admin_api/dependencies/test_session_dependency.py
@lld-synced v0.1
@status   built
@story    US-SEC01-001, US-SEC01-015
@subtask  ST-SEC01-001-BE-09
"""

from typing import Annotated

from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.testclient import TestClient

from apps.admin_api.dependencies.session_dependency import SessionDependency
from libs.common import KIND_USER, Principal, RoleCode, UnauthorizedException


class FakeGuard:
    """Access guard stand-in: records the call and returns a user principal for the one good cookie value."""

    def __init__(self):
        self.calls = []

    async def authorize_session(self, token, permission, route_tenant_id, request_ctx=None):
        self.calls.append((token, str(permission), route_tenant_id, request_ctx))
        if token != "good-session":
            raise UnauthorizedException("no session")
        return Principal(KIND_USER, "u-1", "t-1", RoleCode.TENANT_ADMIN)


def _client(guard, ran):
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    dep = SessionDependency(guard, "sites.read")

    @app.get("/admin/v1/tenants/{tenant_id}/sites")
    def tenant_sites(tenant_id: str, who: Annotated[Principal, Depends(dep)]):
        ran.append(tenant_id)
        return {"user": who.subject_id}

    @app.get("/admin/v1/sites")
    def sites(who: Annotated[Principal, Depends(dep)]):
        ran.append("own")
        return {"user": who.subject_id}

    @app.exception_handler(UnauthorizedException)
    async def refuse(_request: Request, exc: UnauthorizedException):
        return JSONResponse({"error": {"code": exc.code, "message": exc.message, "fields": []}}, status_code=401)

    return TestClient(app)


class TestSessionDependency:
    """
    @class TestSessionDependency
    @story US-SEC01-001, US-SEC01-015
    @subtask ST-SEC01-001-BE-09
    In plain words: the route guard of the console API; one cookie in, one guard call, a principal or a refusal out.
    """

    def test_good_cookie_reaches_the_handler(self):
        """
        @tc -
        @story US-SEC01-001, US-SEC01-015
        @ac AC-SEC01-001-02
        In plain words: the cookie value goes to the guard once; a route without a tenant in its path passes None.
        """
        guard, ran = FakeGuard(), []
        client = _client(guard, ran)
        client.cookies.set("fd_access", "good-session")
        assert client.get("/admin/v1/sites").json() == {"user": "u-1"}
        token, permission, tenant, ctx = guard.calls[0]
        assert (token, permission, tenant) == ("good-session", "sites.read", None)
        assert ctx["route"] == "/admin/v1/sites"

    def test_tenant_in_the_path_is_given_to_the_guard(self):
        """
        @tc -
        @story US-SEC01-001, US-SEC01-015
        @ac AC-SEC01-001-02
        In plain words: a route with a tenant in its path hands that id to the guard, which compares it.
        """
        guard, ran = FakeGuard(), []
        client = _client(guard, ran)
        client.cookies.set("fd_access", "good-session")
        assert client.get("/admin/v1/tenants/t-9/sites").status_code == 200
        assert guard.calls[0][2] == "t-9"

    def test_missing_or_wrong_cookie_is_refused_and_handler_does_not_run(self):
        """
        @tc -
        @story US-SEC01-001, US-SEC01-015
        @ac AC-SEC01-001-02
        In plain words: with no cookie or a wrong one the answer is 401 and the handler never runs.
        """
        guard, ran = FakeGuard(), []
        client = _client(guard, ran)
        assert client.get("/admin/v1/sites").status_code == 401
        client.cookies.set("fd_access", "other")
        assert client.get("/admin/v1/sites").status_code == 401
        assert ran == [] and guard.calls[0][0] is None

    def test_carries_the_guard_mark(self):
        """
        @tc -
        @story US-SEC01-001
        @ac AC-SEC01-001-01
        In plain words: the route inventory can see this dependency as a guard.
        """
        assert SessionDependency(FakeGuard(), "sites.read").is_access_guard is True
