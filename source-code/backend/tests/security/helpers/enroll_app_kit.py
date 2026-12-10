"""
@file     tests/security/helpers/enroll_app_kit.py
@module   Device API: enrolment
@description
  One whole device API on memory stores: keys of two tenants and a sandbox, enrol, verify and identify over the same faces.
  In plain words: `build()` returns a test client and the stores behind it, so a test can enrol and then look at what was kept.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/security/helpers/enroll_app_kit.py
@lld-synced v0.1
@status   built
@story    US-API01-013
@subtask  ST-API01-013-IN-01
"""
import base64
from dataclasses import dataclass
from typing import Any

from starlette.testclient import TestClient

from apps.recognition_api.dependencies.pipeline_dependency import PipelineDependency
from apps.recognition_api.main import create_app
from libs.common import Principal, TenantScope, UnauthorizedException
from libs.ml_runtime.ports.ml_fakes import FakeFaceEmbedder
from libs.pipeline import (
    CallRecordService,
    CaptureStageService,
    CheckPipelineService,
    EnrollmentPipelineService,
    EnrolRequirementPolicy,
)
from libs.pipeline.ports.check_log_fakes import NullUsageCounter
from libs.recognition import Candidate, GroupSizeService, IdentifyService, VerifyService
from tests.security.helpers.memory_enrollment_kit import (
    MemoryLog,
    OkDecoder,
    OkGate,
    OkLive,
    PolicyReader,
    build_service,
)
from tests.security.helpers.memory_rate_limiter import limiter, tenant_gate

TENANT_A, TENANT_B, SANDBOX = "tenant-a", "tenant-b", "tenant-sandbox"
KEYS = {"key-a": ("fdk_a", TENANT_A), "key-b": ("fdk_b", TENANT_B), "key-live-on-sandbox": ("fdk_s", SANDBOX), "sk_test_key": ("sk_test_a", SANDBOX),
        "sk_test_on_live": ("sk_test_b", TENANT_A)}
SCOPES = frozenset({"enroll", "verify", "identify"})


def photo(text: str) -> str:
    """A made-up picture as the text the API takes; the same text is the same face."""
    return base64.b64encode(text.encode()).decode()


def body(person: str = "E-100", face: str = "face-asha", **more: Any) -> dict:
    return {"external_user_id": person, "full_name": "Asha Rao", "group_id": "site-1", "frames": [photo(face), photo(face + "-2")], **more}


class KeyGuard:
    """Header value to principal; anything else is the one 401."""

    def __init__(self, scopes: frozenset = SCOPES) -> None:
        self.scopes = scopes

    async def __call__(self, request):
        entry = KEYS.get(request.headers.get("X-API-Key", ""))
        if entry is None:
            raise UnauthorizedException("no")
        key_id, tenant = entry
        return Principal("key", key_id, tenant, None, self.scopes)


class EnrolledSearch:
    """Reads the faces the enrolment kept: current template of each active employee, by tenant and group; cosine of unit vectors."""

    def __init__(self, employees: Any, templates: Any) -> None:
        self.employees, self.templates = employees, templates

    def _faces(self, tenant_id: str, group_id: str):
        for (tenant, group, outside), row in self.employees.rows.items():
            if tenant == tenant_id and group == group_id and row.active:
                for t in self.templates.current(row.id):
                    yield outside, t["vector"]

    async def group_size(self, tenant_id, group_id):
        return sum(1 for _ in self._faces(tenant_id, group_id))

    async def similarity_to_employee(self, session, scope, group_id, external_user_id, vector):
        for outside, stored in self._faces(scope.tenant_id, group_id):
            if outside == external_user_id:
                return max(0.0, min(1.0, sum(a * b for a, b in zip(stored, vector, strict=True))))
        return None

    async def nearest(self, session, scope, group_id, vector, top_k, exact):
        rows = [(e, sum(a * b for a, b in zip(v, vector, strict=True))) for e, v in self._faces(scope.tenant_id, group_id)]
        return [Candidate(e, e, s) for e, s in sorted(rows, key=lambda r: -r[1])[:top_k]]


class UsageSpy:
    def __init__(self) -> None:
        self.counted: list[tuple] = []

    async def count(self, tenant_id: str, count: bool, photos: int = 0, kind: str | None = None) -> None:
        self.counted.append((tenant_id, count))


@dataclass
class Kit:
    client: TestClient
    employees: Any
    templates: Any
    log: MemoryLog
    usage: UsageSpy
    live: OkLive

    def enrol(self, key: str = "key-a", payload: dict | None = None, **headers: str):
        return self.client.post("/v1/faces/enroll", json=payload or body(), headers={"X-API-Key": key, **headers})

    def verify(self, key: str = "key-a", person: str = "E-100", face: str = "face-asha"):
        return self.client.post("/v1/faces/verify", json={"external_user_id": person, "group_id": "site-1", "frames": [photo(face), photo(face + "-2")]},
                                headers={"X-API-Key": key})

    def identify(self, key: str = "key-a", face: str = "face-asha"):
        return self.client.post("/v1/faces/identify", json={"group_id": "site-1", "frames": [photo(face), photo(face + "-2")]}, headers={"X-API-Key": key})


def build(per_minute: int = 600, gate: Any = None, live_ok: bool = True, fail_on_add: bool = False, blocked: dict | None = None, live: Any = None, decoder: Any = None) -> Kit:
    app = create_app()
    store, employees, templates, _uow = build_service(fail_on_add)
    log, usage, live = MemoryLog(), UsageSpy(), live or OkLive(live_ok)
    records = CallRecordService(log, usage)
    policy_reader, embedder = PolicyReader(), FakeFaceEmbedder()
    capture = CaptureStageService(decoder or OkDecoder(), gate or OkGate(), live)
    enrol = EnrollmentPipelineService(EnrolRequirementPolicy(policy_reader), capture, embedder, store, records, lambda c: TenantScope.for_tenant(c.tenant_id, c.key_id))
    search = EnrolledSearch(employees, templates)
    from tests.security.helpers.memory_enrollment_kit import MemoryUnitOfWork

    verifier = VerifyService(MemoryUnitOfWork(), search)
    check = CheckPipelineService(live, policy_reader, capture, embedder, verifier, records, identifier=IdentifyService(MemoryUnitOfWork(), search, GroupSizeService(search.group_size)))
    for name in ("enroll_guard", "verify_guard", "identify_guard"):
        setattr(app.state, name, KeyGuard())
    app.state.rate_limiter = limiter(per_minute)
    app.state.tenant_gate = tenant_gate(blocked, {SANDBOX})
    app.state.pipelines = PipelineDependency(enrollment=enrol, verify=check, identify=check)
    return Kit(TestClient(app, base_url="https://testserver", raise_server_exceptions=False), employees, templates, log, usage, live)


__all__ = ["KEYS", "SANDBOX", "TENANT_A", "TENANT_B", "NullUsageCounter", "UsageSpy", "body", "build", "photo"]
