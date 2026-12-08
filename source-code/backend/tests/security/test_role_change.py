"""
@file     tests/security/test_role_change.py
@module   Access control
@description
  Access control: a role change applies at once and is audited.
  In plain words: Access control: a role change applies at once and is audited. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/security/test_role_change.py
@lld-synced v0.1
@status   built
@story    US-SEC01-004
@subtask  ST-SEC01-004-BE-02
"""

import asyncio
import inspect
import uuid
from types import SimpleNamespace
from typing import Annotated

import pytest
from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse

from apps.admin_api.dependencies.role_dependency import RoleDependency
from libs.access import RolePermissionPolicy
from libs.accounts import UserService
from libs.common import KIND_USER, ForbiddenException, PermissionCode, Principal, RoleCode

pytestmark = pytest.mark.security

USER_ID = uuid.UUID("00000000-0000-4000-8000-000000000001")
ADMIN_ID = uuid.UUID("00000000-0000-4000-8000-000000000002")


class FakeUsers:
    """In-memory stand-in for UserRepository: one user whose role the next request reads again."""

    def __init__(self, role):
        self.role = role

    async def get(self, user_id):
        return SimpleNamespace(id=user_id, role_code=int(self.role), tenant_id="t-1")

    async def set_role(self, user_id, role_code):
        self.role = RoleCode(int(role_code))


class FakeAudit:
    """Stands in for AuditService: keeps what would be written."""

    def __init__(self):
        self.entries = []

    async def record(self, actor, action, target, result, tenant_id, details):
        self.entries.append(
            {"actor": actor, "action": action, "target": target, "result": result, "tenant_id": tenant_id, "details": details}
        )


class FakeUnitOfWork:
    """Runs the steps in order, like the real unit of work does on success."""

    async def run(self, scope, steps):
        return [await step() for step in steps]


def _user_service(users, audit):
    """Builds UserService from the collaborators the LLD names; skips while the class is still a stub."""
    if UserService.__init__ is object.__init__:
        pytest.skip("UserService is not built yet (ST-SEC01-004-BE-01); these tests turn real with it")
    offered = {
        "users": users, "user_repository": users, "repository": users,
        "audit": audit, "audit_service": audit,
        "role_policy": RolePermissionPolicy(), "policy": RolePermissionPolicy(),
        "unit_of_work": FakeUnitOfWork(), "uow": FakeUnitOfWork(),
    }
    wanted = [n for n in inspect.signature(UserService.__init__).parameters if n != "self"]
    return UserService(**{n: offered[n] for n in wanted if n in offered})


def _run(result):
    """UserService methods are async by the wave rule; a plain return value is accepted too."""
    return asyncio.run(result) if inspect.isawaitable(result) else result


def _app(users):
    """A route behind the real role guard; the caller's role is read from the user store on every request."""
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    guard = RoleDependency(RolePermissionPolicy()).require(PermissionCode.USERS_MANAGE)

    async def principal(_request: Request) -> Principal:
        user = await users.get(USER_ID)
        return Principal(KIND_USER, str(user.id), user.tenant_id, RoleCode(user.role_code))

    async def checked(current: Annotated[Principal, Depends(principal)]) -> Principal:
        return guard(current)

    app.add_api_route("/admin/v1/users", lambda: {"ok": True}, methods=["POST"], dependencies=[Depends(checked)])

    @app.exception_handler(ForbiddenException)
    async def refuse(_request: Request, exc: ForbiddenException) -> JSONResponse:
        return JSONResponse({"error": {"code": exc.code, "message": exc.message, "fields": []}}, status_code=403)

    return app


class TestRoleChange:
    """
    @class TestRoleChange
    @story US-SEC01-004
    @subtask ST-SEC01-004-BE-02
    In plain words: a role change counts from the user's very next request and is written to the audit log.
    """

    def test_new_rights_apply_on_next_request(self, kit):
        """
        @tc TC-SEC01-004-S01
        @story US-SEC01-004
        @ac AC-SEC01-004-01
        In plain words: a Tenant Administrator is made Viewer and the very next call is refused; made back, it works.
        """
        users, audit = FakeUsers(RoleCode.TENANT_ADMIN), FakeAudit()
        service = _user_service(users, audit)
        kit.use_app(lambda: _app(users), lambda _app_obj, _role: {})
        client = kit.client_as("TENANT_ADMIN")
        assert client.post("/admin/v1/users").status_code == 200
        actor = Principal(KIND_USER, str(ADMIN_ID), "t-1", RoleCode.TENANT_ADMIN)
        _run(service.change_role(actor, USER_ID, RoleCode.VIEWER))
        assert client.post("/admin/v1/users").status_code == 403
        _run(service.change_role(actor, USER_ID, RoleCode.TENANT_ADMIN))
        assert client.post("/admin/v1/users").status_code == 200

    def test_role_change_is_in_audit_log(self):
        """
        @tc TC-SEC01-004-S01
        @story US-SEC01-004
        @ac AC-SEC01-004-01
        In plain words: the change leaves an audit entry with who made it, on whom, the old and the new role.
        """
        users, audit = FakeUsers(RoleCode.VIEWER), FakeAudit()
        service = _user_service(users, audit)
        actor = Principal(KIND_USER, str(ADMIN_ID), "t-1", RoleCode.TENANT_ADMIN)
        _run(service.change_role(actor, USER_ID, RoleCode.TENANT_ADMIN))
        assert len(audit.entries) == 1
        entry = audit.entries[0]
        assert str(ADMIN_ID) in str(entry["actor"]) and str(USER_ID) in str(entry["target"])
        assert RoleCode.VIEWER.name in str(entry["details"]) or str(int(RoleCode.VIEWER)) in str(entry["details"])
        assert RoleCode.TENANT_ADMIN.name in str(entry["details"]) or str(int(RoleCode.TENANT_ADMIN)) in str(entry["details"])

    def test_tenant_admin_cannot_grant_a_platform_role(self):
        """
        @tc TC-SEC01-004-S01
        @story US-SEC01-004
        @ac AC-SEC01-004-01
        In plain words: a refused change changes nothing and writes no success entry.
        """
        users, audit = FakeUsers(RoleCode.VIEWER), FakeAudit()
        service = _user_service(users, audit)
        actor = Principal(KIND_USER, str(ADMIN_ID), "t-1", RoleCode.TENANT_ADMIN)
        with pytest.raises(Exception):  # noqa: B017 - the exact error type is UserService's to define
            _run(service.change_role(actor, USER_ID, RoleCode.PLATFORM_SUPER_ADMIN))
        assert users.role == RoleCode.VIEWER
        assert all(e["result"] != "success" for e in audit.entries)
