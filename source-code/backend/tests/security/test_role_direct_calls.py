"""
@file     tests/security/test_role_direct_calls.py
@module   Access control
@description
  Security test: a button hidden for a role is refused when its action is called directly.
  In plain words: calls every registered action as every role that must not use it and expects a 403.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_role_direct_calls.py
@lld-synced v0.1
@status   built
@story    US-SEC01-003
@subtask  ST-SEC01-003-BE-04
"""

from typing import Annotated

import pytest
from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse

from apps.admin_api.dependencies.role_dependency import RoleDependency
from libs.access import RolePermissionPolicy
from libs.common import (
    KIND_USER,
    ForbiddenException,
    PermissionCode,
    Principal,
    RoleCode,
    UnauthorizedException,
)
from tests.security.restricted_actions_register import RestrictedActionRegister

pytestmark = pytest.mark.security

READ_ONLY = (RoleCode.PLATFORM_SUPPORT, RoleCode.VIEWER)

# The starter actions of this epic; each screen epic adds its own with `register.add` (B-16).
REGISTER = RestrictedActionRegister()
REGISTER.add("/admin/v1/sites", "POST", READ_ONLY)
REGISTER.add("/admin/v1/sites/s-1", "DELETE", READ_ONLY)
REGISTER.add("/admin/v1/users", "POST", READ_ONLY)
REGISTER.add("/admin/v1/tenants", "POST", READ_ONLY)

_PERMISSION_OF = {
    ("POST", "/admin/v1/sites"): PermissionCode.SITES_MANAGE,
    ("DELETE", "/admin/v1/sites/{site_id}"): PermissionCode.SITES_MANAGE,
    ("POST", "/admin/v1/users"): PermissionCode.USERS_MANAGE,
    ("POST", "/admin/v1/tenants"): PermissionCode.TENANTS_MANAGE,
}


def _principal(request: Request) -> Principal | None:
    """Test-only: reads the role the kit signed the client in as (the real sign-in is another card)."""
    role = request.headers.get("x-test-role")
    return Principal(KIND_USER, "user-1", "t-1", RoleCode[role]) if role else None


def _build_app() -> FastAPI:
    """The real RoleDependency and RolePermissionPolicy on routes of the starter actions."""
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    roles = RoleDependency(RolePermissionPolicy())

    def guard_for(permission: PermissionCode):
        require = roles.require(permission)

        def guard(principal: Annotated[Principal | None, Depends(_principal)]) -> Principal:
            return require(principal)

        return guard

    for (method, path), permission in _PERMISSION_OF.items():
        app.add_api_route(path, lambda: {"done": True}, methods=[method], dependencies=[Depends(guard_for(permission))])

    @app.exception_handler(ForbiddenException)
    @app.exception_handler(UnauthorizedException)
    async def refuse(_request: Request, exc: Exception) -> JSONResponse:
        body = {"error": {"code": exc.code, "message": exc.message, "fields": []}}
        return JSONResponse(body, status_code=exc.http_status)

    return app


def _issue(_app: object, role: str) -> dict[str, str]:
    return {"x-test-role": role}


def _actions() -> list:
    return [
        pytest.param(action, role, id=f"{action.method} {action.route} as {role.name}")
        for action in REGISTER.actions()
        for role in sorted(action.forbidden_roles)
    ]


class TestRoleDirectCalls:
    """
    @class TestRoleDirectCalls
    @story US-SEC01-003
    @subtask ST-SEC01-003-BE-04
    In plain words: a role without the right gets a 403 when it calls the action directly, whatever the screen hides.
    """

    @pytest.mark.parametrize(("action", "role"), _actions())
    def test_direct_call_refused(self, kit, action, role):
        """
        @tc TC-SEC01-003-S01
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: Platform Support and Viewer call each admin action directly and are refused with 403.
        """
        kit.use_app(_build_app, _issue)
        client = kit.client_as(role)
        response = client.request(action.method, action.route)
        assert response.status_code == 403
        assert response.json()["error"]["code"] == "FORBIDDEN"

    def test_allowed_role_still_gets_through(self, kit):
        """
        @tc TC-SEC01-003-S01
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: the test is not a blanket refusal: the Tenant Administrator may create a site.
        """
        kit.use_app(_build_app, _issue)
        assert kit.client_as(RoleCode.TENANT_ADMIN).post("/admin/v1/sites").status_code == 200

    def test_no_session_is_401_not_403(self, kit):
        """
        @tc TC-SEC01-003-S01
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: with no signed-in user the answer is 401, so the two refusals stay distinct.
        """
        from starlette.testclient import TestClient

        assert TestClient(_build_app()).post("/admin/v1/sites").status_code == 401

    def test_register_refuses_a_weaker_second_entry_and_bad_input(self):
        """
        @tc TC-SEC01-003-S01
        @story US-SEC01-003
        @ac AC-SEC01-003-01
        In plain words: the register takes each action once and refuses entries it cannot test.
        """
        register = RestrictedActionRegister()
        register.add("/admin/v1/x", "post", [RoleCode.VIEWER])
        for route, method, roles in [("/admin/v1/x", "POST", [RoleCode.VIEWER]), ("x", "POST", [RoleCode.VIEWER]),
                                     ("/y", "TRACE", [RoleCode.VIEWER]), ("/y", "POST", []), ("/y", "POST", [1])]:
            with pytest.raises(ValueError):
                register.add(route, method, roles)
