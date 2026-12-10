"""
@file     tests/api/test_erase_face_route.py
@module   Privacy
@description
  Tests of DELETE /v1/faces/{external_user_id}.
  In plain words: the tenant comes from the key, the group is optional, the reply holds only the record id, no key is 401, a flood is 429, no service installed is 503, a missing person is 404.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-001
@subtask  ST-API07-001-BE-02
"""
import uuid
from types import SimpleNamespace

from starlette.testclient import TestClient

from apps.recognition_api.dependencies.rate_limit_dependency import RateLimitDependency
from apps.recognition_api.main import create_app
from config.security_settings import SecuritySettings
from libs.common import InvalidRequestException, Principal, UnauthorizedException
from libs.employees import EmployeeNotFoundException
from tests.security.helpers.memory_rate_limiter import tenant_gate

TENANT = str(uuid.uuid4())
KEY = Principal("key", "fdk_abc", TENANT, None, frozenset({"erase"}))
RECORD = str(uuid.uuid4())


class Guard:
    async def __call__(self, request):
        if request.headers.get("X-API-Key") != "good":
            raise UnauthorizedException("no")
        return KEY


class Counter:
    def __init__(self, allowed=True) -> None:
        self.allowed = allowed

    async def hit(self, bucket, limit, window):
        return SimpleNamespace(allowed=self.allowed, remaining=3, retry_after=20)


class Erasure:
    def __init__(self) -> None:
        self.calls = []

    async def erase_by_outside_id(self, tenant, by, outside, group=None):
        self.calls.append((tenant, by, outside, group))
        if outside == "missing":
            raise EmployeeNotFoundException()
        if outside == "bad":
            raise InvalidRequestException([("external_user_id", "invalid")])
        return RECORD


def client(service=True, allowed=True):
    app = create_app()
    erasure = Erasure()
    app.state.erase_guard = Guard()
    app.state.tenant_gate = tenant_gate(set())
    app.state.rate_limiter = RateLimitDependency(Counter(allowed), SecuritySettings(environment="test"))
    if service:
        app.state.erasure = erasure
    return TestClient(app, base_url="https://testserver"), erasure


def delete(c, path="/v1/faces/E100", key="good"):
    return c.delete(path, headers={"X-API-Key": key})


class TestEraseFaceRoute:
    def test_the_tenant_is_the_keys_and_the_reply_holds_only_the_record_id(self):
        """@tc TC-API07-001-P62"""
        c, erasure = client()
        reply = delete(c, "/v1/faces/E100?group_id=north&tenant_id=other")
        assert reply.status_code == 200 and reply.headers["cache-control"] == "no-store"
        body = reply.json()
        assert body["outcome"] == "ok" and body["data"] == {"deletion_record_id": RECORD} and body["error"] is None
        assert erasure.calls == [(uuid.UUID(TENANT), "fdk_abc", "E100", "north")]

    def test_no_key_and_a_wrong_key_are_401(self):
        """@tc TC-API07-001-S63"""
        c, erasure = client()
        assert c.delete("/v1/faces/E100").status_code == 401
        assert delete(c, key="wrong").status_code == 401
        assert erasure.calls == []

    def test_a_missing_person_is_404_and_a_bad_id_is_400(self):
        """@tc TC-API07-001-S64"""
        c, _ = client()
        assert delete(c, "/v1/faces/missing").status_code == 404
        assert delete(c, "/v1/faces/bad").status_code == 400

    def test_no_service_is_503_and_a_flood_is_429(self):
        """@tc TC-API07-001-S65"""
        c, _ = client(service=False)
        assert delete(c).status_code == 503
        c, erasure = client(allowed=False)
        assert delete(c).status_code == 429 and erasure.calls == []


class TestEraseScope:
    def test_the_delete_door_needs_its_own_scope_and_a_key_can_be_made_with_it(self):
        """@tc TC-API07-001-S66"""
        from apps.recognition_api.runtime.real_guards import PERMISSION
        from libs.api_keys.services.key_console_service import SCOPES

        assert PERMISSION["erase_guard"] == "erase" and "erase" in SCOPES
        assert all(PERMISSION[name] != "erase" for name in PERMISSION if name != "erase_guard")
