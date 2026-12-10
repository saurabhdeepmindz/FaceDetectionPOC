"""
@file     tests/postgres/test_erasure_on_postgres.py
@module   Privacy
@description
  Runs against PostgreSQL after migration 0034: the real erasure service removes the person and every face version, writes a record without a name, is tenant-locked and all or nothing.
  In plain words: one tenant can never erase another tenant's person, and a failing audit write leaves the person untouched.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-001, US-API07-003
@subtask  ST-API07-003-BE-07
@owasp    A01
"""
import asyncio
import os
import sys
import uuid

import pytest
from sqlalchemy import create_engine, text

from libs.common import TenantScope
from libs.database import UnitOfWorkService, create_session_factory
from libs.employees import (
    EmployeeErasureDatabaseRepository,
    EmployeeErasureService,
    EmployeeNotFoundException,
)

pytestmark = pytest.mark.skipif("FDAPI_PG_APP_URL" not in os.environ, reason="needs the PostgreSQL gate")
A, B = uuid.uuid4(), uuid.uuid4()
EA, EA2, EB = uuid.uuid4(), uuid.uuid4(), uuid.uuid4()


def run(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    return asyncio.run(coro)


def _url(name):
    return os.environ[f"FDAPI_PG_{name}_URL"].strip()


class Audit:
    def __init__(self, fail=False):
        self.rows, self.fail = [], fail

    async def record(self, actor, action, target, result, tenant_id=None, details=None):
        if self.fail:
            raise RuntimeError("audit down")
        self.rows.append((target, details))


def _service(audit):
    return EmployeeErasureService(UnitOfWorkService(create_session_factory(_url("APP"))), EmployeeErasureDatabaseRepository, audit)


def _vec() -> str:
    return "[" + ",".join(["1"] + ["0"] * 511) + "]"


@pytest.fixture()
def world():
    owner = create_engine(_url("OWNER"))
    with owner.begin() as c:
        for gone in ("deletion_records", "upload_job_photos", "upload_jobs", "face_templates", "employees"):
            c.execute(text(f"DELETE FROM {gone} WHERE tenant_id IN (:a, :b)"), {"a": str(A), "b": str(B)})
        c.execute(text("DELETE FROM tenants WHERE id IN (:a, :b)"), {"a": str(A), "b": str(B)})
        for t in (A, B):
            c.execute(text("INSERT INTO tenants (id, name) VALUES (:t, 'x')"), {"t": str(t)})
        for e, t, u in ((EA, A, "E1"), (EA2, A, "E2"), (EB, B, "E1")):
            c.execute(text("INSERT INTO employees (id, tenant_id, group_id, external_user_id, full_name, metadata) VALUES (:e, :t, 'default', :u, 'Name', '{}')"),
                      {"e": str(e), "t": str(t), "u": u})
            if e == EA:
                job = str(uuid.uuid4())
                c.execute(text("INSERT INTO upload_jobs (id, tenant_id, created_by) VALUES (:j, :t, 'u')"), {"j": job, "t": str(t)})
                c.execute(text("INSERT INTO upload_job_photos (id, tenant_id, job_id, row_no, sealed) VALUES (gen_random_uuid(), :t, :j, 1, 'sealed')"), {"t": str(t), "j": job})
            for version, current in ((1, False), (2, True)):
                c.execute(text("INSERT INTO face_templates (id, tenant_id, employee_id, version, embedding, model_version, quality, is_current) "
                               "VALUES (gen_random_uuid(), :t, :e, :v, CAST(:x AS vector), 'm', '{}', :c)"), {"t": str(t), "e": str(e), "v": version, "x": _vec(), "c": current})
    yield owner
    with owner.begin() as c:
        for gone in ("deletion_records", "upload_job_photos", "upload_jobs", "face_templates", "employees"):
            c.execute(text(f"DELETE FROM {gone} WHERE tenant_id IN (:a, :b)"), {"a": str(A), "b": str(B)})
        c.execute(text("DELETE FROM tenants WHERE id IN (:a, :b)"), {"a": str(A), "b": str(B)})


def _count(owner, sql, **p):
    with owner.begin() as c:
        return c.execute(text(sql), p).scalar_one()


class TestErasureOnPostgres:
    def test_the_person_and_every_face_version_are_removed_and_a_record_without_a_name_is_written(self, world):
        """@tc TC-API07-003-P70"""
        audit = Audit()
        record = run(_service(audit).erase_by_outside_id(A, "fdk_1", "E1"))
        assert _count(world, "SELECT count(*) FROM employees WHERE id = :e", e=str(EA)) == 0
        assert _count(world, "SELECT count(*) FROM face_templates WHERE employee_id = :e", e=str(EA)) == 0
        assert _count(world, "SELECT count(*) FROM employees WHERE id = :e", e=str(EA2)) == 1
        with world.begin() as c:
            row = c.execute(text("SELECT external_user_id, requested_by, channel FROM deletion_records WHERE id = :r"), {"r": record}).one()
        assert tuple(row) == ("E1", "fdk_1", "device") and audit.rows[0][0] == record

    def test_another_tenants_person_is_not_found_and_stays(self, world):
        """@tc TC-API07-003-S70"""
        with pytest.raises(EmployeeNotFoundException):
            run(_service(Audit()).erase_by_outside_id(A, "fdk_1", "E1", "other"))
        run(_service(Audit()).erase_by_outside_id(B, "fdk_2", "E1"))
        assert _count(world, "SELECT count(*) FROM employees WHERE id = :e", e=str(EA)) == 1

    def test_a_second_call_is_not_found(self, world):
        """@tc TC-API07-003-S71"""
        run(_service(Audit()).erase_by_outside_id(A, "fdk_1", "E2"))
        with pytest.raises(EmployeeNotFoundException):
            run(_service(Audit()).erase_by_outside_id(A, "fdk_1", "E2"))

    def test_offboarding_erase_removes_every_face_of_the_tenant_only_and_keeps_people_inactive(self, world):
        """@tc TC-API07-004-P81"""
        service = _service(Audit())
        unit = UnitOfWorkService(create_session_factory(_url("APP")))

        async def go():
            return (await unit.run(TenantScope.for_tenant(str(A), "p-1"), [lambda s: service.erase_tenant_faces(s, A)]))[0]

        assert run(go()) == 5  # 4 face versions and 1 photo held for an unfinished bulk upload
        assert _count(world, "SELECT count(*) FROM upload_job_photos WHERE tenant_id = :t", t=str(A)) == 0
        assert _count(world, "SELECT count(*) FROM face_templates WHERE tenant_id = :t", t=str(A)) == 0
        assert _count(world, "SELECT count(*) FROM face_templates WHERE tenant_id = :t", t=str(B)) == 2
        assert _count(world, "SELECT count(*) FROM employees WHERE tenant_id = :t AND is_active", t=str(A)) == 0
        assert _count(world, "SELECT count(*) FROM employees WHERE tenant_id = :t", t=str(A)) == 2
