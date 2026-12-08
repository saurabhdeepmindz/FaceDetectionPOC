"""
@file     tests/api/test_enroll_route.py
@module   Device API: enrolment
@description
  Tests of the enrol route through the app.
  In plain words: a key enrols a person; the tenant comes from the key; bad bodies are 400 naming the field; no guard or pipeline is 503.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/api/test_enroll_route.py
@lld-synced v0.1
@status   built
@story    US-API01-001
@subtask  ST-API01-001-BE-08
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


class Guard:
    async def __call__(self, request):
        if request.headers.get("X-API-Key") != "good":
            raise UnauthorizedException("no")
        return KEY


def app_with(guard=True, pipeline=True):
    app = create_app()
    store, employees, _templates, _ = build_service()
    log = MemoryLog()
    if guard:
        app.state.enroll_guard = Guard()
        app.state.rate_limiter = limiter()
        app.state.tenant_gate = tenant_gate()
    if pipeline:
        capture = CaptureStageService(OkDecoder(), OkGate(), OkLive())
        service = EnrollmentPipelineService(EnrolRequirementPolicy(PolicyReader()), capture, Embedder(), store, CallRecordService(log),
                                            lambda c: TenantScope.for_tenant(c.tenant_id, c.key_id))
        app.state.pipelines = PipelineDependency(service)
    return TestClient(app, base_url="https://testserver"), employees, log


def post(client, body=BODY, key="good", **kw):
    return client.post("/v1/faces/enroll", json=body, headers={"X-API-Key": key}, **kw)


class TestEnrollRoute:
    """
    @class TestEnrollRoute
    @story US-API01-001
    @subtask ST-API01-001-BE-08
    In plain words: the tests of the enrol route.
    """

    def test_enrol_succeeds_with_the_contract_reply(self):
        """
        @tc TC-API01-001-P01
        @story US-API01-001
        """
        client, employees, log = app_with()
        response = post(client)
        assert response.status_code == 200
        reply = response.json()
        assert set(reply) == {"request_id", "outcome", "data", "error"} and reply["outcome"] == "enrolled" and reply["error"] is None
        assert reply["data"]["template_version"] == 1 and reply["request_id"] == response.headers["X-Request-Id"]
        assert next(iter(employees.rows))[0] == "tenant-a" and len(log.rows) == 1

    def test_tenant_comes_from_the_key_not_the_body(self):
        """
        @tc TC-API01-001-S01
        @story US-API01-001
        """
        client, employees, _ = app_with()
        assert post(client, {**BODY, "tenant_id": "tenant-b"}).status_code == 400
        assert employees.rows == {}

    def test_bad_fields_are_400_naming_the_field(self):
        """
        @tc TC-API01-001-J01
        @story US-API01-001
        """
        client, _, _ = app_with()
        response = post(client, {**BODY, "group_id": "bad id!"})
        assert response.status_code == 400
        assert "group_id" in str(response.json()["error"])
        assert client.post("/v1/faces/enroll", content=b"not json", headers={"content-type": "application/json", "X-API-Key": "good"}).status_code == 400

    def test_address_instead_of_image_is_invalid_image(self):
        """
        @tc TC-API01-001-J03
        @story US-API01-001
        """
        client, employees, _ = app_with()
        response = post(client, {**BODY, "frames": ["QUJD", "http://169.254.169.254/x"]})
        assert response.status_code == 400 and response.json()["error"]["code"] == "INVALID_IMAGE"
        assert employees.rows == {}

    def test_wrong_key_is_401_and_nothing_runs(self):
        """
        @tc TC-API01-001-P03
        @story US-API01-001
        """
        client, employees, _ = app_with()
        assert post(client, key="bad").status_code == 401 and employees.rows == {}

    def test_no_guard_or_no_pipeline_is_503(self):
        """
        @tc -
        @story US-API01-001
        """
        assert post(app_with(guard=False)[0]).status_code == 503
        assert post(app_with(pipeline=False)[0]).status_code == 503
