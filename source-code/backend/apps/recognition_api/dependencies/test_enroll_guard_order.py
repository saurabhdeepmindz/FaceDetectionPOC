"""
@file     apps/recognition_api/dependencies/test_enroll_guard_order.py
@module   Device API: enrolment
@description
  Tests of the order of checks on the enrol route.
  In plain words: the key is checked first, then the body, and only then are the images read.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/dependencies/test_enroll_guard_order.py
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-01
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


class TestGuardOrder:
    """
    @class TestGuardOrder
    @story US-API01-007
    @subtask ST-API01-007-BE-01
    @owasp A01 AC-SEC-API-01-01
    In plain words: nothing is read or decoded for a caller who has no good key or a bad body.
    """

    def test_key_before_body_before_images(self):
        """
        @tc TC-API01-007-J01
        @story US-API01-007
        @owasp A01 AC-SEC-API-01-01
        """
        spy = Spy()
        client, employees = build(spy)
        h = {"X-API-Key": "bad"}
        assert client.post("/v1/faces/enroll", json=BODY, headers=h).status_code == 401
        assert client.post("/v1/faces/enroll", content=b"not json", headers={**h, "content-type": "application/json"}).status_code == 401
        assert spy.calls == ["guard", "guard"] and employees.rows == {}
        spy.calls.clear()
        bad_body = client.post("/v1/faces/enroll", json={**BODY, "group_id": "bad id!"}, headers={"X-API-Key": "good"})
        assert bad_body.status_code == 400 and spy.calls == ["guard"]
        spy.calls.clear()
        assert client.post("/v1/faces/enroll", json=BODY, headers={"X-API-Key": "good"}).status_code == 200
        assert spy.calls[0] == "guard" and "decode" in spy.calls

    def test_the_refusal_for_a_bad_key_is_the_same_whether_or_not_the_body_is_good(self):
        """
        @tc TC-API01-007-S01
        @story US-API01-007
        @owasp A07 AC-SEC-API-01-12
        """
        client, _ = build(Spy())
        a = client.post("/v1/faces/enroll", json=BODY, headers={"X-API-Key": "bad"})
        b = client.post("/v1/faces/enroll", json={"junk": 1}, headers={"X-API-Key": "bad"})
        assert a.status_code == b.status_code == 401
        assert a.json()["error"] == b.json()["error"]

    def test_no_key_header_at_all_is_refused_before_the_body(self):
        """
        @tc -
        @story US-API01-007
        """
        spy = Spy()
        client, _ = build(spy)
        assert client.post("/v1/faces/enroll", json=BODY).status_code == 401 and "decode" not in spy.calls
