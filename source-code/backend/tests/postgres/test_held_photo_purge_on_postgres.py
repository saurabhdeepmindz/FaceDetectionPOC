"""
@file     tests/postgres/test_held_photo_purge_on_postgres.py
@module   Privacy
@description
  Runs against PostgreSQL: the real purge service finds old unfinished bulk uploads of every tenant with the platform role, then closes each one in its own tenant's session: waiting rows refused with the reason, photos deleted, job done; a fresh job is untouched.
  In plain words: an old held photo does not stay for ever, and one tenant's pass never touches another tenant's fresh job.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-006
@subtask  ST-API07-006-BE-03
@owasp    A02 A04
"""
import asyncio
import os
import sys
import uuid

import pytest
from sqlalchemy import create_engine, text

from libs.bulk_upload import HeldPhotoPurgeService, UploadJobDatabaseRepository
from libs.database import PerCallRepositoryService, UnitOfWorkService, create_session_factory

pytestmark = pytest.mark.skipif("FDAPI_PG_PLATFORM_URL" not in os.environ, reason="needs the PostgreSQL gate")
A, B = uuid.uuid4(), uuid.uuid4()
OLD_A, FRESH_A, OLD_B = uuid.uuid4(), uuid.uuid4(), uuid.uuid4()


def run(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    return asyncio.run(coro)


def _url(name):
    return os.environ[f"FDAPI_PG_{name}_URL"].strip()


class Audit:
    def __init__(self):
        self.rows = []

    async def record(self, **kw):
        self.rows.append(kw)


def _wipe(c):
    for gone in ("upload_job_photos", "upload_job_rows", "upload_jobs"):
        c.execute(text(f"DELETE FROM {gone} WHERE tenant_id IN (:a, :b)"), {"a": str(A), "b": str(B)})
    c.execute(text("DELETE FROM tenants WHERE id IN (:a, :b)"), {"a": str(A), "b": str(B)})


@pytest.fixture()
def world():
    owner = create_engine(_url("OWNER"))
    with owner.begin() as c:
        _wipe(c)
        for t in (A, B):
            c.execute(text("INSERT INTO tenants (id, name) VALUES (:t, 'x')"), {"t": str(t)})
        for job, tenant, age in ((OLD_A, A, 10), (FRESH_A, A, 1), (OLD_B, B, 12)):
            c.execute(text("INSERT INTO upload_jobs (id, tenant_id, created_by, state, total, created_at) VALUES (:j, :t, 'u', 'queued', 2, now() - make_interval(days => :d))"), {"j": str(job), "t": str(tenant), "d": age})
            for n in (1, 2):
                c.execute(text("INSERT INTO upload_job_rows (id, tenant_id, job_id, row_no, employee_id, name, group_id) VALUES (gen_random_uuid(), :t, :j, :n, 'E', 'N', 'g')"), {"t": str(tenant), "j": str(job), "n": n})
                c.execute(text("INSERT INTO upload_job_photos (id, tenant_id, job_id, row_no, sealed) VALUES (gen_random_uuid(), :t, :j, :n, 'sealed')"), {"t": str(tenant), "j": str(job), "n": n})
    yield owner
    with owner.begin() as c:
        _wipe(c)


def _count(owner, sql, **p):
    with owner.begin() as c:
        return c.execute(text(sql), p).scalar_one()


def _service(audit):
    return HeldPhotoPurgeService(UnitOfWorkService(create_session_factory(_url("APP"))), UploadJobDatabaseRepository,
                                 PerCallRepositoryService(create_session_factory(_url("PLATFORM")), UploadJobDatabaseRepository), audit)


class TestHeldPhotoPurgeOnPostgres:
    def test_old_jobs_of_every_tenant_lose_their_photos_and_a_fresh_job_keeps_them(self, world):
        """@tc TC-API07-006-P70"""
        audit = Audit()
        assert run(_service(audit).run()) == 4
        for job in (OLD_A, OLD_B):
            assert _count(world, "SELECT count(*) FROM upload_job_photos WHERE job_id = :j", j=str(job)) == 0
            assert _count(world, "SELECT count(*) FROM upload_job_rows WHERE job_id = :j AND result = 'refused' AND reason_code = 'UPLOAD_EXPIRED'", j=str(job)) == 2
            assert tuple(world.begin().__enter__().execute(text("SELECT state, processed, refused FROM upload_jobs WHERE id = :j"), {"j": str(job)}).one()) == ("done", 2, 2)
        assert _count(world, "SELECT count(*) FROM upload_job_photos WHERE job_id = :j", j=str(FRESH_A)) == 2
        assert _count(world, "SELECT state FROM upload_jobs WHERE id = :j", j=str(FRESH_A)) == "queued"
        assert len(audit.rows) == 2 and all(r["details"]["event"] == "held_photos_purged" for r in audit.rows)

    def test_a_second_pass_finds_nothing(self, world):
        """@tc TC-API07-006-P71"""
        run(_service(Audit()).run())
        assert run(_service(Audit()).run()) == 0
