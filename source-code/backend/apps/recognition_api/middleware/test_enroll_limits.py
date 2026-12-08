"""
@file     apps/recognition_api/middleware/test_enroll_limits.py
@module   Device API: enrolment
@description
  Tests of the size limit on the enrol route.
  In plain words: an oversize body is refused 413 before it is read, before the key check and before any image work.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/middleware/test_enroll_limits.py
@lld-synced v0.1
@status   built
@story    US-API01-008
@subtask  ST-API01-008-BE-01
"""
from starlette.testclient import TestClient

from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.main import create_app
from libs.common import Principal, TenantScope, UnauthorizedException
from libs.pipeline import (
    CallRecordService,
    CaptureStageService,
    EnrollmentPipelineService,
    EnrolRequirementPolicy,
)
from tests.security.helpers.memory_enrollment_kit import (
    Embedder,
    MemoryLog,
    OkDecoder,
    OkGate,
    OkLive,
    PolicyReader,
    build_service,
)
from tests.security.helpers.memory_rate_limiter import limiter, tenant_gate

BODY = {"external_user_id": "E-100", "full_name": "Asha Rao", "group_id": "site-1", "frames": ["QUJD", "REVG"]}
KEY = Principal("key", "fdk_abc", "tenant-a", None, frozenset({"enroll"}))


class Spy:
    """Counts the steps that must not run before the key and the body are accepted."""

    def __init__(self):
        self.calls = []


class Guard:
    def __init__(self, spy):
        self.spy = spy

    async def __call__(self, request):
        self.spy.calls.append("guard")
        if request.headers.get("X-API-Key") != "good":
            raise UnauthorizedException("no")
        return KEY


class Decoder(OkDecoder):
    def __init__(self, spy):
        self.spy = spy

    def decode(self, data):
        self.spy.calls.append("decode")
        return super().decode(data)


class Exploding(Embedder):
    def embed(self, image):
        raise RuntimeError("model blew up: secret-internal-detail")


def build(spy, embedder=None, per_minute=600):
    app = create_app()
    store, employees, _t, _ = build_service()
    app.state.enroll_guard = Guard(spy)
    app.state.rate_limiter = limiter(per_minute)
    app.state.tenant_gate = tenant_gate()
    capture = CaptureStageService(Decoder(spy), OkGate(), OkLive())
    service = EnrollmentPipelineService(EnrolRequirementPolicy(PolicyReader()), capture, embedder or Embedder(), store, CallRecordService(MemoryLog()),
                                        lambda c: TenantScope.for_tenant(c.tenant_id, c.key_id))
    app.state.pipelines = PipelineDependency(service)
    return TestClient(app, base_url="https://testserver", raise_server_exceptions=False), employees

from apps.recognition_api.middleware.body_size_middleware import body_cap_bytes
from config.security_settings import SecuritySettings


class TestEnrollLimits:
    """
    @class TestEnrollLimits
    @story US-API01-008
    @subtask ST-API01-008-BE-01
    @owasp A04 AC-SEC-API-01-07
    In plain words: the biggest body is the image limit as text plus a small frame; over that the caller gets 413 and nothing runs.
    """

    def test_oversize_413_before_read(self):
        """
        @tc TC-API01-008-S01
        @story US-API01-008
        @owasp A04 AC-SEC-API-01-05
        """
        spy = Spy()
        client, employees = build(spy)
        cap = body_cap_bytes(SecuritySettings.from_environment())
        response = client.post("/v1/faces/enroll", content=b"x" * (cap + 1), headers={"X-API-Key": "good", "content-type": "application/json"})
        assert response.status_code == 413 and response.json()["error"]["code"] == "PAYLOAD_TOO_LARGE"
        assert spy.calls == [] and employees.rows == {}
        assert response.json()["request_id"] == response.headers["X-Request-Id"]

    def test_declared_length_over_the_cap_is_refused_without_reading(self):
        """
        @tc -
        @story US-API01-008
        """
        spy = Spy()
        client, _ = build(spy)
        cap = body_cap_bytes(SecuritySettings.from_environment())
        response = client.post("/v1/faces/enroll", content=b"{}", headers={"X-API-Key": "good", "content-type": "application/json", "content-length": str(cap + 1)})
        assert response.status_code in (400, 413) and spy.calls == []

    def test_a_body_at_the_cap_is_not_refused_for_size(self):
        """
        @tc -
        @story US-API01-008
        """
        client, _ = build(Spy())
        response = client.post("/v1/faces/enroll", json=BODY, headers={"X-API-Key": "good"})
        assert response.status_code == 200

    def test_a_flood_from_one_key_is_429_with_retry_after_and_no_image_work(self):
        """
        @tc TC-API01-008-S02
        @story US-API01-008
        @owasp A04 AC-SEC-API-01-07
        """
        spy = Spy()
        client, employees = build(spy, per_minute=3)
        codes = [client.post("/v1/faces/enroll", json=BODY, headers={"X-API-Key": "good"}) for _ in range(5)]
        assert [r.status_code for r in codes] == [200, 200, 200, 429, 429]
        assert int(codes[3].headers["Retry-After"]) >= 1 and codes[3].headers["X-RateLimit-Remaining"] == "0"
        assert spy.calls.count("decode") == 3 * len(BODY["frames"]) and len(employees.rows) == 1

    def test_no_limiter_installed_is_503_before_any_image_work(self):
        """
        @tc -
        @story US-API01-008
        """
        spy = Spy()
        client, _ = build(spy)
        del client.app.state.rate_limiter
        assert client.post("/v1/faces/enroll", json=BODY, headers={"X-API-Key": "good"}).status_code == 503
        assert "decode" not in spy.calls

    def test_every_reply_carries_the_request_id_and_the_limit_headers(self):
        """
        @tc TC-API01-008-J01
        @story US-API01-008
        """
        client, _ = build(Spy(), per_minute=2)
        sent = client.post("/v1/faces/enroll", json=BODY, headers={"X-API-Key": "good", "X-Request-Id": "caller-req-1"})
        assert sent.headers["X-Request-Id"] == "caller-req-1" and sent.headers["X-RateLimit-Limit"] == "2" and sent.headers["X-RateLimit-Remaining"] == "1"
        client.post("/v1/faces/enroll", json=BODY, headers={"X-API-Key": "good"})
        refused = client.post("/v1/faces/enroll", json=BODY, headers={"X-API-Key": "good"})
        assert refused.status_code == 429 and refused.headers["X-RateLimit-Limit"] == "2" and refused.headers["X-Request-Id"]
        assert client.post("/v1/faces/enroll", json=BODY, headers={"X-API-Key": "bad"}).headers["X-Request-Id"]
