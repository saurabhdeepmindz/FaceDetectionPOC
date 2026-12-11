"""
@file     apps/admin_api/routers/workspace/test_group_gate_limits_router.py
@module   Presence gate
@description
  The three group-limit routes as a console would call them.
  In plain words: a tenant Administrator reads, saves and resets a group's limits; a Viewer is refused; a limit out of range is a 400 that names the field.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R122)
@lld-synced v0.1
@status   built
@story    US-API04-003, US-API04-004
@subtask  ST-API04-004-BE-04
"""
import uuid

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.testclient import TestClient

from apps.admin_api.routers.workspace import build_policy_router
from libs.common import KIND_USER, BaseApiException, ForbiddenException, InvalidRequestException, Principal, RoleCode
from libs.policy import GroupGateLimitService
from libs.policy.repositories.group_gate_limit.fakes import MemoryGroupGateLimitRepository

TENANT = str(uuid.uuid4())


class Unit:
    async def run(self, scope, steps):
        for step in steps:
            await step(None)


class Audit:
    async def record(self, **kw):
        return None


class Policy:
    async def read(self, who):
        return {}


def _client(role=RoleCode.TENANT_ADMIN):
    async def principal_of(request: Request) -> Principal:
        return Principal(KIND_USER, "u1", TENANT, role=role)

    app = FastAPI()
    app.include_router(build_policy_router(Policy(), principal_of, GroupGateLimitService(Unit(), MemoryGroupGateLimitRepository(), Audit())))

    @app.exception_handler(BaseApiException)
    async def refuse(_r: Request, exc: BaseApiException):
        return JSONResponse({"error": {"code": exc.code, "fields": getattr(exc, "issues", [])}}, status_code=exc.http_status)

    return TestClient(app)


class TestGroupGateLimitsRouter:
    """
    @class TestGroupGateLimitsRouter
    @story US-API04-003, US-API04-004
    @subtask ST-API04-004-BE-04
    In plain words: list, save and reset over HTTP.
    """

    def test_save_list_and_reset(self):
        """
        @tc TC-API04-003-J01
        @story US-API04-003
        In plain words: a saved group shows in the list; a reset removes it; a second reset is 404; every answer is no-store.
        """
        client = _client()
        saved = client.put("/admin/v1/policy/groups/gate-a", json={"limits": {"max_yaw": 30}})
        assert saved.status_code == 200 and saved.json()["changed"] == ["max_yaw"] and saved.headers["cache-control"].startswith("no-store")
        assert [g["group_id"] for g in client.get("/admin/v1/policy/groups").json()["groups"]] == ["gate-a"]
        assert client.delete("/admin/v1/policy/groups/gate-a").status_code == 204
        assert client.delete("/admin/v1/policy/groups/gate-a").status_code == 404

    def test_out_of_range_is_400_and_names_the_field(self):
        """
        @tc TC-API04-004-J01
        @story US-API04-004
        In plain words: a yaw of 90 degrees is refused and the field is named.
        """
        response = _client().put("/admin/v1/policy/groups/gate-a", json={"limits": {"max_yaw": 90}})
        assert response.status_code == 400 and response.json()["error"]["fields"] == [{"field": "max_yaw", "rule": "out_of_range"}]

    def test_a_viewer_is_refused_on_every_route(self):
        """
        @tc TC-API04-004-J02
        @story US-API04-004
        In plain words: 403 for a Viewer on list, save and reset.
        """
        client = _client(RoleCode.VIEWER)
        assert client.get("/admin/v1/policy/groups").status_code == 403
        assert client.put("/admin/v1/policy/groups/g", json={"limits": {"max_yaw": 20}}).status_code == 403
        assert client.delete("/admin/v1/policy/groups/g").status_code == 403

    def test_extra_body_fields_and_too_many_limits_are_refused(self):
        """
        @tc TC-API04-004-J03
        @story US-API04-004
        In plain words: a body with anything besides `limits`, or with 9 entries, never reaches the service.
        """
        client = _client()
        assert client.put("/admin/v1/policy/groups/g", json={"limits": {"max_yaw": 20}, "tenant_id": "x"}).status_code in (400, 422)
        assert client.put("/admin/v1/policy/groups/g", json={"limits": {f"l{i}": 1 for i in range(9)}}).status_code in (400, 422)
