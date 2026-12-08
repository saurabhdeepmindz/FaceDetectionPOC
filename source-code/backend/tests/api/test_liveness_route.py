"""
@file     tests/api/test_liveness_route.py
@module   Device API: live person
@description
  Tests of POST /v1/faces/liveness.
  In plain words: guard, tenant from the key, reply by key scope, spoof 422 with code, fail closed, no-store.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/tests/api/test_liveness_route.py
@lld-synced v0.1
@status   built
@story    US-API03-001
@subtask  ST-API03-001-BE-08
@contract C-API03-01
"""

from types import SimpleNamespace

from starlette.testclient import TestClient

from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.dependencies.rate_limit_dependency import RateLimitDependency
from apps.recognition_api.main import create_app
from config.security_settings import SecuritySettings
from libs.common import Principal, UnauthorizedException
from libs.pipeline import PhotoRejectedException

BODY = {"frames": ["QUJD", "REVG"]}
DEVICE = Principal("key", "fdk_abc", "tenant-a", None, frozenset({"liveness"}))
ADMIN = Principal("key", "fdk_adm", "tenant-a", None, frozenset({"liveness", "admin"}))
SEEN = {"is_live": True, "tier": "burst", "score": 0.91, "reason": None, "gate": {}, "pass_code": "LIVE_MULTI_FRAME_VERIFIED", "weaker_tier": False,
        "signals": {"face_change": 0.7, "rule": 0.0}}


class Guard:
    def __init__(self, principal) -> None:
        self.principal = principal

    async def __call__(self, request):
        if request.headers.get("X-API-Key") != "good":
            raise UnauthorizedException("no")
        return self.principal


class Counter:
    async def hit(self, bucket, limit, window):
        return SimpleNamespace(allowed=True, remaining=9, retry_after=0)


class Pipeline:
    def __init__(self, result=SEEN, refuse=None) -> None:
        self.result, self.refuse, self.calls = result, refuse, []

    async def run_recorded(self, tenant_id, key_prefix, request_id, photos, ir_image, challenge_id):
        self.calls.append((tenant_id, key_prefix, photos, ir_image, challenge_id))
        if self.refuse:
            raise self.refuse
        return self.result


def client(principal=DEVICE, pipe=None, guard=True, limiter=True, pipeline=True):
    app = create_app()
    pipe = pipe or Pipeline()
    if guard:
        app.state.liveness_guard = Guard(principal)
    if limiter:
        app.state.rate_limiter = RateLimitDependency(Counter(), SecuritySettings(environment="test"))
    if pipeline:
        app.state.pipelines = PipelineDependency(liveness=pipe)
    return TestClient(app, base_url="https://testserver"), pipe


def post(c, body=BODY, key="good"):
    return c.post("/v1/faces/liveness", json=body, headers={"X-API-Key": key})


class TestLivenessRoute:
    """
    @class TestLivenessRoute
    @story US-API03-001
    @subtask ST-API03-001-BE-08
    In plain words: the tests of the standalone live-person route.
    """

    def test_live_reply_for_a_device_key_has_a_band_and_no_signals(self):
        """
        @tc TC-API03-001-J01
        @story US-API03-001
        """
        c, pipe = client()
        r = post(c)
        body = r.json()
        assert r.status_code == 200 and r.headers["Cache-Control"] == "no-store" and body["outcome"] == "live"
        assert body["data"]["tier"] == "burst" and body["data"]["score_band"] == "high" and body["data"]["signals"] is None
        assert "0.91" not in r.text and pipe.calls == [("tenant-a", "fdk_abc", ["QUJD", "REVG"], None, None)]
        assert r.headers["X-RateLimit-Limit"] == "600" and r.headers["X-RateLimit-Remaining"] == "9"

    def test_admin_scope_sees_the_signals(self):
        """
        @tc TC-API03-001-P01
        @story US-API03-001
        @owasp A02 AC-SEC-API-03-16
        """
        c, _ = client(principal=ADMIN)
        assert post(c).json()["data"]["signals"] == {"face_change": 0.7, "rule": 0.0}

    def test_a_spoof_is_422_with_its_code_and_no_numbers(self):
        """
        @tc TC-API03-001-S01
        @story US-API03-001
        @owasp A05 AC-SEC-API-03-17
        """
        refuse = PhotoRejectedException("PLANAR_MOTION_SPOOF_DETECTED", "A live face could not be confirmed.", "Please show a live face.")
        c, _ = client(pipe=Pipeline(refuse=refuse))
        r = post(c)
        assert r.status_code == 422 and r.json()["error"]["code"] == "PLANAR_MOTION_SPOOF_DETECTED"
        assert not any(w in r.text.lower() for w in ("threshold", "rigid", "score"))

    def test_a_bad_body_is_400_and_the_pipeline_is_not_called(self):
        """
        @tc TC-API03-010-S02
        @story US-API03-010
        """
        c, pipe = client()
        assert post(c, {"frames": ["QUJD"]}).status_code in (400, 422)
        assert post(c, {"frames": ["QUJD", "REVG"], "tenant_id": "other"}).status_code in (400, 422)
        assert c.post("/v1/faces/liveness", content=b"not json", headers={"X-API-Key": "good"}).status_code in (400, 422)
        assert pipe.calls == []

    def test_no_key_is_401_and_a_missing_part_is_503(self):
        """
        @tc TC-API03-001-S02
        @story US-API03-001
        """
        c, _ = client()
        assert post(c, key="bad").status_code == 401
        for missing in ({"guard": False}, {"limiter": False}, {"pipeline": False}):
            assert post(client(**missing)[0]).status_code == 503
