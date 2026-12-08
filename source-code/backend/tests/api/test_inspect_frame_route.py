"""
@file     tests/api/test_inspect_frame_route.py
@module   Device API: presence gate
@description
  Tests of POST /v1/faces/inspect-frame.
  In plain words: guard, tenant from the key, ready and not-ready replies, bad bodies, flood, fail closed, no log row.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/tests/api/test_inspect_frame_route.py
@lld-synced v0.1
@status   built
@story    US-API04-005
@subtask  ST-API04-005-BE-01
@contract C-API04-05
"""

from types import SimpleNamespace

from starlette.testclient import TestClient

from apps.recognition_api.dependencies.rate_limit_dependency import RateLimitDependency
from apps.recognition_api.main import create_app
from apps.recognition_api.routers.presence_gate import router
from config.security_settings import SecuritySettings
from libs.common import Principal, UnauthorizedException
from libs.presence_gate import GateFigures, GateModelUnavailableException, InspectResult

BODY = {"image": "QUJD", "mode": "verify"}
KEY = Principal("key", "fdk_abc", "tenant-a", None, frozenset({"device"}))
READY = InspectResult(True, None, "Hold still.", GateFigures(face_height_pct=40.0, faces_found=1))
FAR = InspectResult(False, "ROAMING_TOO_FAR", "Step closer.", GateFigures(face_height_pct=9.0, faces_found=1))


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


class Service:
    def __init__(self, result=READY, error=None) -> None:
        self.result, self.error, self.calls = result, error, []

    def inspect(self, tenant_id, image, mode):
        self.calls.append((tenant_id, image, mode))
        if self.error:
            raise self.error
        return self.result


def client(service=None, guard=True, limiter=True, allowed=True):
    app = create_app()
    svc = service or Service()
    if guard:
        app.state.inspect_guard = Guard()
    if limiter:
        app.state.rate_limiter = RateLimitDependency(Counter(allowed), SecuritySettings(environment="test"))
    if service is not False:
        app.state.inspect_frame = svc
    return TestClient(app, base_url="https://testserver"), svc


def post(c, body=BODY, key="good"):
    return c.post("/v1/faces/inspect-frame", json=body, headers={"X-API-Key": key})


class TestInspectFrameRoute:
    """
    @class TestInspectFrameRoute
    @story US-API04-005
    @subtask ST-API04-005-BE-01
    In plain words: the tests of the inspect-frame route.
    """

    def test_ready_and_not_ready_are_both_200(self):
        """
        @tc TC-API04-005-J01
        @story US-API04-005
        """
        c, svc = client()
        r = post(c)
        assert r.status_code == 200 and r.headers["Cache-Control"] == "no-store" and r.json()["data"]["ready"] is True
        assert svc.calls == [("tenant-a", b"ABC", "verify")]
        assert r.headers["X-RateLimit-Limit"] == "600" and r.headers["X-RateLimit-Remaining"] == "3"
        far = post(client(Service(FAR))[0]).json()["data"]
        assert (far["ready"], far["code"], far["hint"]) == (False, "ROAMING_TOO_FAR", "Step closer.") and far["figures"]["face_height_pct"] == 9.0

    def test_the_door_exports_the_router_only(self):
        """
        @tc TC-API04-005-C05
        @story US-API04-005
        """
        import apps.recognition_api.routers.presence_gate as door
        assert door.__all__ == ["router"] and door.router is router

    def test_bad_bodies_are_refused_before_any_image_work(self):
        """
        @tc TC-API04-005-S02
        @story US-API04-005
        @owasp A03 AC-SEC-API-04-05
        """
        c, svc = client()
        assert post(c, {"image": "QUJD", "mode": "other"}).status_code == 400
        assert post(c, {"image": "http://169.254.169.254/x", "mode": "verify"}).status_code == 400
        assert post(c, {**BODY, "tenant_id": "other"}).status_code == 400
        assert c.post("/v1/faces/inspect-frame", content=b"nope", headers={"X-API-Key": "good"}).status_code == 400
        assert svc.calls == []

    def test_a_model_failure_is_503(self):
        """
        @tc TC-API04-005-S04
        @story US-API04-005
        """
        r = post(client(Service(error=GateModelUnavailableException()))[0])
        assert r.status_code == 503 and r.json()["error"]["code"] == "SERVICE_UNAVAILABLE"

    def test_no_key_is_401_a_flood_is_429_and_a_missing_part_is_503(self):
        """
        @tc TC-API04-005-J06
        @story US-API04-005
        """
        c, _ = client()
        assert post(c, key="bad").status_code == 401
        flood = post(client(allowed=False)[0])
        assert flood.status_code == 429 and flood.headers["Retry-After"] == "20"
        for missing in ({"guard": False}, {"limiter": False}, {"service": False}):
            assert post(client(**missing)[0]).status_code == 503
