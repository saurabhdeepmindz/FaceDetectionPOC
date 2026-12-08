"""
@file     tests/api/test_enroll_guard_wiring.py
@module   Device API: enrolment
@description
  The real key check, scope check, refusal record and wrong-key counter wired in front of the enrol route.
  In plain words: a wrong, revoked, unknown or malformed key gets one identical 401; a key without the enrol scope gets 403; both are recorded; a guesser is stopped.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/api/test_enroll_guard_wiring.py
@lld-synced v0.1
@status   built
@story    US-API01-007
@subtask  ST-API01-007-BE-02
@owasp   A01 AC-SEC-API-01-01
"""
import hashlib

from starlette.testclient import TestClient

from apps.recognition_api.dependencies.api_key_dependency import ApiKeyDependency
from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.main import create_app
from libs.access import AccessGuardService, FailedKeyGuardService, RolePermissionPolicy
from libs.access.services.api_key_authentication_service import ApiKeyAuthenticationService
from libs.access.services.refusal_recorder_service import RefusalRecorderService
from libs.api_keys import KeyVerificationService
from libs.audit import InMemoryAuditWriter
from libs.cache import InMemoryCacheStore, KeyCacheService
from libs.common import TenantScope
from libs.observability import LogSinkPort, MetricsService, SecurityLogService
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

TENANT = "11111111-1111-4111-8111-111111111111"
ENROLL_KEY, RECOGNIZE_KEY, REVOKED_KEY = "enrollkey." + "e" * 24, "readkey1." + "r" * 24, "oldkey12." + "o" * 24
BODY = {"external_user_id": "E-100", "full_name": "Asha Rao", "group_id": "site-1", "frames": ["QUJD", "REVG"]}


class Lookup:
    def __init__(self):
        def row(raw, status, scopes):
            return {"key_hash": hashlib.sha256(raw.encode()).hexdigest(), "tenant_id": TENANT, "status": status, "scopes": scopes}

        self.rows = {"enrollkey": row(ENROLL_KEY, "active", ["enroll"]), "readkey1": row(RECOGNIZE_KEY, "active", ["recognize"]),
                     "oldkey12": row(REVOKED_KEY, "revoked", ["enroll"])}

    async def find_by_key_id(self, key_id):
        return self.rows.get(key_id)


class Sink(LogSinkPort):
    def __init__(self):
        self.lines = []

    def write(self, line):
        self.lines.append(line)


def build(limit=20, blocked=None):
    app = create_app()
    audit, sink, alerts = InMemoryAuditWriter(), Sink(), []
    recorder = RefusalRecorderService(SecurityLogService(sink), audit, MetricsService())
    auth = ApiKeyAuthenticationService(KeyVerificationService(Lookup()), KeyCacheService(InMemoryCacheStore()))
    guard = AccessGuardService(auth, auth, RolePermissionPolicy(), recorder)
    app.state.enroll_guard = ApiKeyDependency(FailedKeyGuardService(guard, InMemoryCacheStore(), alerts.append, limit=limit), "enroll")
    app.state.rate_limiter = limiter()
    app.state.tenant_gate = tenant_gate(blocked)
    store, employees, _t, _ = build_service()
    capture = CaptureStageService(OkDecoder(), OkGate(), OkLive())
    app.state.pipelines = PipelineDependency(EnrollmentPipelineService(
        EnrolRequirementPolicy(PolicyReader()), capture, Embedder(), store, CallRecordService(MemoryLog()),
        lambda c: TenantScope.for_tenant(c.tenant_id, c.key_id)))
    return TestClient(app, base_url="https://testserver"), employees, audit, sink, alerts


def post(client, key, body=BODY):
    return client.post("/v1/faces/enroll", json=body, headers={"X-API-Key": key} if key is not None else {})


class TestEnrollGuardWiring:
    """
    @class TestEnrollGuardWiring
    @story US-API01-007
    @subtask ST-API01-007-BE-02
    @owasp A01 AC-SEC-API-01-01
    In plain words: the tests of the real guard chain in front of the enrol route.
    """

    def test_a_good_enrol_key_enrols_in_the_tenant_of_the_key(self):
        """
        @tc TC-API01-007-S03
        @story US-API01-007
        @owasp A01 AC-SEC-API-01-03
        """
        client, employees, _, _, _ = build()
        assert post(client, ENROLL_KEY).status_code == 200
        assert next(iter(employees.rows))[0] == TENANT
        assert post(client, ENROLL_KEY, {**BODY, "tenant_id": "other"}).status_code == 400

    def test_wrong_unknown_revoked_and_malformed_keys_get_one_identical_401(self):
        """
        @tc TC-API01-007-S01
        @story US-API01-007
        @owasp A07 AC-SEC-API-01-12
        """
        client, employees, _, _, _ = build()
        replies = []
        for key in (None, "", "nodot", "enrollkey.wrongsecret", "nokey123." + "x" * 24, REVOKED_KEY):
            r = post(client, key)
            assert r.status_code == 401, key
            replies.append(r.json()["error"])
        assert all(e == replies[0] for e in replies) and employees.rows == {}

    def test_a_key_without_the_enrol_scope_is_403_and_nothing_runs(self):
        """
        @tc TC-API01-007-S02
        @story US-API01-007
        @owasp A01 AC-SEC-API-01-02
        """
        client, employees, _, _, _ = build()
        assert post(client, RECOGNIZE_KEY).status_code == 403 and employees.rows == {}

    def test_refusals_are_recorded_by_reason_and_never_with_the_key(self):
        """
        @tc -
        @story US-API01-007
        @owasp A09 AC-SEC-API-01-12
        """
        client, _, audit, sink, _ = build()
        post(client, "enrollkey.wrongsecret")
        post(client, RECOGNIZE_KEY)
        assert len(audit.entries) == 2
        shown = str(audit.entries) + str(sink.lines)
        assert "wrongsecret" not in shown and RECOGNIZE_KEY not in shown and ENROLL_KEY not in shown

    def test_repeated_wrong_keys_are_limited_and_alerted_once(self):
        """
        @tc TC-API01-007-S04
        @story US-API01-007
        @owasp A07 AC-SEC-API-01-12
        """
        client, _, _, _, alerts = build(limit=5)
        codes = [post(client, f"enrollkey.guess{i}").status_code for i in range(8)]
        assert codes == [401] * 5 + [429] * 3
        assert len(alerts) == 1 and alerts[0]["failures"] == 5

    def test_a_suspended_or_offboarded_tenant_is_refused_and_nothing_is_stored(self):
        """
        @tc TC-API01-007-J01
        @story US-API01-007
        @owasp A01 AC-SEC-API-01-03
        """
        for status in ("suspended", "offboarded"):
            client, employees, _, _, _ = build(blocked={TENANT: status})
            response = post(client, ENROLL_KEY)
            assert response.status_code == 403 and response.json()["error"]["code"] == "TENANT_SUSPENDED"
            assert employees.rows == {}

    def test_no_tenant_gate_installed_is_503_not_a_pass(self):
        """
        @tc -
        @story US-API01-007
        """
        client, employees, _, _, _ = build()
        del client.app.state.tenant_gate
        assert post(client, ENROLL_KEY).status_code == 503 and employees.rows == {}
