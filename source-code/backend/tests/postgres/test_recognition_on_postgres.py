"""
@file     tests/postgres/test_recognition_on_postgres.py
@module   Device API: recognition
@description
  Runs against a real PostgreSQL 16 with pgvector: the row-level lock when the search forgets its tenant filter (S06), and the recall and time of the nearest search.
  In plain words: two tenants with the same face never see each other, and the index finds what an exact scan finds, fast.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API02-016, US-API02-017
@subtask  ST-API02-016-IN-01, ST-API02-017-IN-02
"""
import os
import statistics
import uuid

import numpy as np
import pytest
from sqlalchemy import create_engine, text

from libs.recognition.repositories.vector_search.database import (
    INDEX_OPTIONS,
    NEAREST_SQL,
    POOL_SQL,
    SIZE_SQL,
    vector_text,
)

pytestmark = pytest.mark.skipif("FDAPI_PG_APP_URL" not in os.environ, reason="runs in the PostgreSQL gate (scripts/db/run_pg_gate.sh)")
ROWS = int(os.environ.get("FDAPI_RECALL_ROWS", "20000"))
QUERIES = int(os.environ.get("FDAPI_RECALL_QUERIES", "100"))
TOP_K = 3
RECALL_TARGET, TIME_TARGET_MS = 0.99, 5.0
MATCH_FLOOR = 0.30  # the platform minimum threshold: a face below it is never a match, so its rank among strangers does not matter
NO_FILTER = "SELECT e.external_user_id FROM face_templates t JOIN employees e ON e.id = t.employee_id WHERE t.is_current AND e.is_active"
KEEP = os.environ.get("FDAPI_RECALL_KEEP") == "1"  # leave the loaded tenant in the test database for tuning runs
REUSE_TENANT = os.environ.get("FDAPI_RECALL_TENANT")  # a tenant already loaded in a kept test database (skips the slow loading)


def _engine(name):
    return create_engine(os.environ[f"FDAPI_PG_{name}_URL"])


LATENT = 32  # a face has few real degrees of freedom (pose, light, identity features); the 512 numbers are a mix of about this many
NOISE = 0.25


def _faces(count: int) -> "np.ndarray":
    """Stand-in faces with the structure real embeddings have: 512 numbers made from 32 free values plus a little noise (not uniform random numbers, which no model produces
    and which no graph index can search). Real photos from ABC must confirm the figures."""
    rng = np.random.default_rng(20261207)
    mix = rng.normal(size=(LATENT, 512))
    data = rng.normal(size=(count, LATENT)) @ mix + NOISE * rng.normal(size=(count, 512))
    return data / np.linalg.norm(data, axis=1, keepdims=True)


def _seed_tenant(c, tenant, count, prefix):
    c.execute(text("INSERT INTO tenants (id, name) VALUES (:t, 'x')"), {"t": tenant})
    c.execute(text("INSERT INTO employees (id, tenant_id, group_id, external_user_id, full_name, metadata) "
                   "SELECT gen_random_uuid(), :t, 'g', :p || i, 'N', '{}' FROM generate_series(1, :n) i"), {"t": tenant, "p": prefix, "n": count})
    ids = [r[0] for r in c.execute(text("SELECT id FROM employees WHERE tenant_id = :t ORDER BY external_user_id"), {"t": tenant})]
    faces = _faces(count)
    for start in range(0, count, 2000):
        rows = [{"t": tenant, "e": str(ids[i]), "v": vector_text(tuple(float(x) for x in faces[i]))} for i in range(start, min(start + 2000, count))]
        c.execute(text("INSERT INTO face_templates (id, tenant_id, employee_id, version, embedding, model_version, quality, is_current) "
                       "VALUES (gen_random_uuid(), :t, :e, 1, CAST(:v AS vector), 'm', '{}', true)"), rows)


def _probe(stored: str) -> list[float]:
    """A new photo of an enrolled person: the stored face plus noise, about 0.7 alike (cosine), as a real probe is. A probe equal to a stored face, or one far from every
    face, is not what a terminal sends; the other 99,999 faces of strangers are all about equally far (random faces), so only the true match is a clear nearest."""
    base = np.array([float(x) for x in stored.strip("[]").split(",")])
    noise = np.random.default_rng(abs(hash(stored)) % (2**32)).normal(0.0, 1.0, base.shape) * float(np.linalg.norm(base)) / np.sqrt(base.size)
    return list(base + noise)


class TestRecognitionOnPostgres:
    """
    @class TestRecognitionOnPostgres
    @story US-API02-016
    @subtask ST-API02-016-IN-01
    @owasp A01 AC-SEC-API-02-20
    In plain words: the real database, the real index.
    """

    def test_search_without_tenant_filter_still_sees_only_own_tenant(self):
        """
        @tc TC-API02-016-S06
        @story US-API02-016
        @owasp A01 AC-SEC-API-02-20
        """
        a, b = str(uuid.uuid4()), str(uuid.uuid4())
        owner = _engine("OWNER")
        with owner.begin() as c:
            c.execute(text("DELETE FROM face_templates"))
            c.execute(text("DELETE FROM employees"))
            for tenant, who in ((a, "a-only"), (b, "b-only")):
                c.execute(text("INSERT INTO tenants (id, name) VALUES (:t, 'x')"), {"t": tenant})
                c.execute(text("INSERT INTO employees (id, tenant_id, group_id, external_user_id, full_name, metadata) VALUES (gen_random_uuid(), :t, 'g', :u, 'N', '{}')"),
                          {"t": tenant, "u": who})
            c.execute(text("INSERT INTO face_templates (id, tenant_id, employee_id, version, embedding, model_version, quality, is_current) "
                           "SELECT gen_random_uuid(), tenant_id, id, 1, CAST(:v AS vector), 'm', '{}', true FROM employees"), {"v": vector_text((1.0,) + (0.0,) * 511)})
        try:
            with _engine("APP").connect() as c, c.begin():
                c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": a})
                assert [r[0] for r in c.execute(text(NO_FILTER))] == ["a-only"]
            with _engine("APP").connect() as c, c.begin():
                assert list(c.execute(text(NO_FILTER))) == []  # no tenant set: nothing at all
        finally:
            with owner.begin() as c:
                c.execute(text("DELETE FROM face_templates"))
                c.execute(text("DELETE FROM employees"))
                c.execute(text("DELETE FROM tenants WHERE id IN (:a, :b)"), {"a": a, "b": b})

    def test_group_size_counts_the_own_tenant_group_only(self):
        """
        @tc TC-API02-004-P03
        @story US-API02-004
        @owasp A01 AC-SEC-API-02-20
        """
        a, b = str(uuid.uuid4()), str(uuid.uuid4())
        owner = _engine("OWNER")
        with owner.begin() as c:
            c.execute(text("DELETE FROM face_templates"))
            c.execute(text("DELETE FROM employees"))
            _seed_tenant(c, a, 3, "a")
            _seed_tenant(c, b, 5, "b")
        try:
            with _engine("APP").connect() as c, c.begin():
                c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": a})
                assert c.execute(SIZE_SQL, {"tenant_id": a, "group_id": "g"}).scalar() == 3
                assert c.execute(SIZE_SQL, {"tenant_id": a, "group_id": "other"}).scalar() == 0
                assert c.execute(SIZE_SQL, {"tenant_id": b, "group_id": "g"}).scalar() == 0  # another tenant's group is invisible by row-level security
        finally:
            with owner.begin() as c:
                c.execute(text("DELETE FROM face_templates"))
                c.execute(text("DELETE FROM employees"))
                c.execute(text("DELETE FROM tenants WHERE id IN (:a, :b)"), {"a": a, "b": b})

    def test_recall_and_search_time(self):
        """
        @tc TC-API02-017-P01
        @story US-API02-017
        """
        tenant = REUSE_TENANT or str(uuid.uuid4())
        owner = _engine("OWNER")
        if not REUSE_TENANT:
            with owner.begin() as c:
                c.execute(text("DELETE FROM face_templates"))
                c.execute(text("DELETE FROM employees"))
                c.execute(text("DROP INDEX IF EXISTS ix_face_templates_embedding"))
                _seed_tenant(c, tenant, ROWS, "r")
            with owner.begin() as c:
                c.execute(text("CREATE INDEX ix_face_templates_embedding ON face_templates USING hnsw (embedding vector_cosine_ops) WITH (m = 16, ef_construction = 64)"))
                c.execute(text("ANALYZE face_templates"))
                c.execute(text("ANALYZE employees"))
        try:
            recall, times = self._measure(tenant)
            report = f"rows {self._count(tenant)}; queries {QUERIES}; top_k {TOP_K}; recall {recall:.4f}; search ms mean {statistics.mean(times):.2f}, p50 {statistics.median(times):.2f}, p95 {sorted(times)[int(len(times) * 0.95) - 1]:.2f}"
            print(report)
            out = os.environ.get("FDAPI_RECALL_REPORT")
            if out:
                open(out, "w", encoding="utf-8").write(report + "\n")
            assert recall >= RECALL_TARGET
            assert statistics.median(times) < TIME_TARGET_MS
        finally:
            if not REUSE_TENANT and not KEEP:
                with owner.begin() as c:
                    c.execute(text("DELETE FROM face_templates"))
                    c.execute(text("DELETE FROM employees"))
                    c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": tenant})

    @staticmethod
    def _count(tenant):
        with _engine("OWNER").connect() as c:
            return c.execute(text("SELECT count(*) FROM face_templates WHERE tenant_id = :t"), {"t": tenant}).scalar()

    @staticmethod
    def _measure(tenant):
        with _engine("OWNER").connect() as c:
            stored = [r[0] for r in c.execute(text("SELECT embedding::text FROM face_templates WHERE tenant_id = :t ORDER BY random() LIMIT :n"), {"t": tenant, "n": QUERIES})]
        queries = [vector_text(tuple(_probe(row))) for row in stored]
        hits, total, times = 0, 0, []
        with _engine("APP").connect() as c, c.begin():
            c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": tenant})
            for option in INDEX_OPTIONS:
                c.execute(option)
            for q in queries:
                params = {"tenant_id": tenant, "group_id": "g", "vector": q, "top_k": TOP_K, "pool": 50}
                found = {r[1] for r in c.execute(POOL_SQL, params) if r[0] is not None}  # the repository's own index query
                plan = c.execute(text("EXPLAIN (ANALYZE, FORMAT JSON) " + POOL_SQL.text), params).scalar()
                times.append(float(plan[0]["Execution Time"]))  # the server's own time for the search, without the network
                c.execute(text("SET LOCAL enable_indexscan = off"))
                exact = {r[1] for r in c.execute(NEAREST_SQL, params) if r[2] >= MATCH_FLOOR}  # only faces that could be a match count
                c.execute(text("SET LOCAL enable_indexscan = on"))
                hits, total = hits + len(found & exact), total + len(exact)
        return hits / total, times
