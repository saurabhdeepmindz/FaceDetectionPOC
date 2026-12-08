"""
@file     apps/recognition_api/presenters/test_enroll_error_mapping.py
@module   Device API: enrolment
@description
  Tests of the error mapping on the enrol route.
  In plain words: an unexpected failure is a 503 in the standard body and shows no internal detail.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/presenters/test_enroll_error_mapping.py
@lld-synced v0.1
@status   built
@story    US-API01-009
@subtask  ST-API01-009-BE-02
"""
from starlette.testclient import TestClient

from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.main import create_app
from libs.common import Principal, ServiceUnavailableException, TenantScope, UnauthorizedException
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


class Down(Embedder):
    def embed(self, image):
        raise ServiceUnavailableException()


def build(spy, embedder=None):
    app = create_app()
    store, employees, _t, _ = build_service()
    app.state.enroll_guard = Guard(spy)
    app.state.rate_limiter = limiter()
    app.state.tenant_gate = tenant_gate()
    capture = CaptureStageService(Decoder(spy), OkGate(), OkLive())
    service = EnrollmentPipelineService(EnrolRequirementPolicy(PolicyReader()), capture, embedder or Embedder(), store, CallRecordService(MemoryLog()),
                                        lambda c: TenantScope.for_tenant(c.tenant_id, c.key_id))
    app.state.pipelines = PipelineDependency(service)
    return TestClient(app, base_url="https://testserver", raise_server_exceptions=False), employees


class TestEnrollErrorMapping:
    """
    @class TestEnrollErrorMapping
    @story US-API01-009
    @subtask ST-API01-009-BE-02
    In plain words: nothing unexpected leaks out; the caller sees the standard error body.
    """

    def test_unexpected_error_is_503_body(self):
        """
        @tc TC-API01-009-J01
        @story US-API01-009
        A service that is down (the model, the database) is a 503 in the standard body and nothing is half saved.
        """
        client, employees = build(Spy(), embedder=Down())
        response = client.post("/v1/faces/enroll", json=BODY, headers={"X-API-Key": "good"})
        reply = response.json()
        assert response.status_code == 503 and set(reply) >= {"request_id", "error"} and reply["error"]["code"] == "SERVICE_UNAVAILABLE"
        assert reply["request_id"] == response.headers["X-Request-Id"] and employees.rows == {}

    def test_a_failure_nobody_expected_is_the_standard_body_with_no_inside_detail(self):
        """
        @tc TC-API01-009-S01
        @story US-API01-009
        @owasp A05 AC-SEC-API-01-08
        """
        client, employees = build(Spy(), embedder=Exploding())
        response = client.post("/v1/faces/enroll", json=BODY, headers={"X-API-Key": "good"})
        assert response.status_code == 500 and response.json()["error"]["code"]
        assert "secret-internal-detail" not in response.text and "Traceback" not in response.text and "RuntimeError" not in response.text
        assert employees.rows == {}

    def test_known_refusals_keep_their_own_codes(self):
        """
        @tc -
        @story US-API01-009
        """
        client, _ = build(Spy())
        assert client.post("/v1/faces/enroll", json={**BODY, "frames": []}, headers={"X-API-Key": "good"}).status_code == 400
        assert client.post("/v1/faces/enroll", json=BODY, headers={"X-API-Key": "bad"}).status_code == 401
