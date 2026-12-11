"""
@file     tests/security/helpers/memory_enrollment_kit.py
@module   Device API: enrolment
@description
  In-memory stand-ins for the enrolment tests: employees, templates, a unit of work that rolls back, the call log, gate, live person, embedder, decoder.
  In plain words: test data only; no real person and no real photo.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/tests/security/helpers/memory_enrollment_kit.py
@lld-synced v0.1
@status   built
@story    US-API01-005
@subtask  ST-API01-005-BE-09
"""

import copy
from dataclasses import dataclass
from typing import Any

from libs.common import TenantScope
from libs.employees import EmployeeRecord, EnrollmentService
from libs.ml_runtime import DecodedImage, FaceEmbedding
from libs.pipeline import GateVerdict, LiveVerdict, TenantCheckPolicy


class MemoryUnitOfWork:
    """Runs the steps; if one raises, every write of the unit is undone (the stores are restored from a snapshot)."""

    def __init__(self, *stores: Any) -> None:
        self.stores, self.scopes, self.commits, self.rollbacks = stores, [], 0, 0

    async def run(self, scope: TenantScope, steps: list) -> list:
        self.scopes.append(scope)
        snapshot = [copy.deepcopy(s.__dict__) for s in self.stores]
        try:
            out = [await step(object()) for step in steps]
        except Exception:
            for s, saved in zip(self.stores, snapshot, strict=True):
                s.__dict__.clear()
                s.__dict__.update(saved)
            self.rollbacks += 1
            raise
        self.commits += 1
        return out


class MemoryEmployees:
    def __init__(self) -> None:
        self.rows: dict[tuple, EmployeeRecord] = {}
        self.next_id = 1

    async def get_for_update(self, session, scope, group_id, external_user_id):
        return self.rows.get((scope.tenant_id, group_id, external_user_id))

    async def create(self, session, scope, group_id, external_user_id, full_name, metadata):
        row = EmployeeRecord(f"e{self.next_id}", group_id, external_user_id, full_name, True)
        self.next_id += 1
        self.rows[(scope.tenant_id, group_id, external_user_id)] = row
        return row

    async def update_details(self, session, scope, employee_id, full_name, metadata):
        for key, row in self.rows.items():
            if row.id == employee_id:
                self.rows[key] = EmployeeRecord(row.id, row.group_id, row.external_user_id, full_name, row.active)
                return self.rows[key]
        raise KeyError(employee_id)

    def deactivate(self, tenant_id: str, group_id: str, external_user_id: str) -> None:
        key = (tenant_id, group_id, external_user_id)
        r = self.rows[key]
        self.rows[key] = EmployeeRecord(r.id, r.group_id, r.external_user_id, r.full_name, False)


class MemoryTemplates:
    def __init__(self, fail_on_add: bool = False) -> None:
        self.rows: list[dict] = []
        self.fail_on_add = fail_on_add

    async def retire_current(self, session, employee_id):
        old = None
        for r in self.rows:
            if r["employee"] == employee_id and r["current"]:
                r["current"], old = False, r["version"]
        return old

    async def add_current(self, session, employee_id, vector, model_version, quality):
        if self.fail_on_add:
            raise RuntimeError("disk full")
        version = 1 + sum(1 for r in self.rows if r["employee"] == employee_id)
        self.rows.append({"employee": employee_id, "version": version, "current": True, "vector": vector, "model": model_version})
        return version

    def current(self, employee_id: str) -> list[dict]:
        return [r for r in self.rows if r["employee"] == employee_id and r["current"]]


def build_service(fail_on_add: bool = False):
    employees, templates = MemoryEmployees(), MemoryTemplates(fail_on_add)
    uow = MemoryUnitOfWork(employees, templates)
    return EnrollmentService(uow, employees, templates), employees, templates, uow


class MemoryLog:
    def __init__(self, fail: bool = False) -> None:
        self.rows, self.fail = [], fail

    async def write(self, row) -> None:
        if self.fail:
            raise RuntimeError("log down")
        self.rows.append(row)


class OkDecoder:
    def decode(self, data: bytes) -> DecodedImage:
        return DecodedImage(100, 100, data)


class OkGate:
    def __init__(self, verdict: GateVerdict | None = None) -> None:
        self.verdict = verdict or GateVerdict(True, 0, figures={"yaw": 1.0, "faces_found": 1})

    def assess(self, images, profile):
        return self.verdict


class OkLive:
    def __init__(self, ok: bool = True) -> None:
        self.ok, self.calls = ok, 0

    def consume_challenge(self, tenant_id, challenge_id):
        return True

    def check(self, images, tier, **_ignored):
        self.calls += 1
        return LiveVerdict(self.ok, tier, 0.9, None if self.ok else "SPOOF_DETECTED_PASSIVE_PAD")


class Embedder:
    def embed(self, image):
        return FaceEmbedding((0.5,) * 512, "model-1")


class PolicyReader:
    def __init__(self, liveness_on: bool = True, min_photos: int = 1) -> None:
        self.policy = TenantCheckPolicy(0.6, 0.4, True, liveness_on, min_photos, False, False, False, False)

    def read(self, tenant_id):
        return self.policy


@dataclass(frozen=True)
class FakeCommand:
    tenant_id: str = "tenant-a"
    key_id: str = "fdk_abc"
    external_user_id: str = "E-100"
    full_name: str = "Asha Rao"
    group_id: str = "site-1"
    photos: tuple = ("QUJD", "REVG")
    ir_image: str | None = None
    challenge_id: str | None = None
    metadata: dict = None
    require_liveness: bool | None = None
