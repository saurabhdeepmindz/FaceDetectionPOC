"""
@file     tests/postgres/test_duplicate_face_on_postgres.py
@module   Device API: enrolment
@description
  Runs against a real PostgreSQL 16 with pgvector: the query behind the duplicate-face check (R105).
  In plain words: it finds the closest face of another active employee of the same tenant in any group, never the same employee, never another tenant's face.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.2.md
@pseudo-source none
@lld-synced v0.2
@status   built
@story    US-API01-016
@subtask  ST-API01-016-BE-03
"""
import os
import uuid

import pytest
from sqlalchemy import create_engine, text

from libs.recognition.repositories.vector_search.database import OTHER_SQL, vector_text

pytestmark = pytest.mark.skipif("FDAPI_PG_APP_URL" not in os.environ, reason="runs in the PostgreSQL gate (scripts/db/run_pg_gate.sh)")
A, B = str(uuid.uuid4()), str(uuid.uuid4())
E_SAME, E_OTHER_GROUP, E_INACTIVE, E_OLD, E_B = (str(uuid.uuid4()) for _ in range(5))


def _engine(name):
    return create_engine(os.environ[f"FDAPI_PG_{name}_URL"])


def _vec(first: float, second: float = 0.0) -> str:
    return vector_text((first, second) + (0.0,) * 510)


@pytest.fixture(scope="module")
def faces():
    owner = _engine("OWNER")
    clean = ("DELETE FROM face_templates WHERE tenant_id IN ('%s', '%s')" % (A, B), "DELETE FROM employees WHERE tenant_id IN ('%s', '%s')" % (A, B))
    with owner.begin() as c:
        for t in (A, B):
            c.execute(text("INSERT INTO tenants (id, name) VALUES (:t, 'x')"), {"t": t})
        rows = ((E_SAME, A, "g1", "same-1", 1.0, True, True), (E_OTHER_GROUP, A, "g2", "other-1", 0.9, True, True),
                (E_INACTIVE, A, "g1", "gone-1", 1.0, False, True), (E_OLD, A, "g1", "old-1", 1.0, True, False), (E_B, B, "g1", "b-1", 1.0, True, True))
        for e, t, g, u, x, active, current in rows:
            c.execute(text("INSERT INTO employees (id, tenant_id, group_id, external_user_id, full_name, metadata, is_active) VALUES (:e, :t, :g, :u, 'N', '{}', :a)"),
                      {"e": e, "t": t, "g": g, "u": u, "a": active})
            c.execute(text("INSERT INTO face_templates (id, tenant_id, employee_id, version, embedding, model_version, quality, is_current) "
                           "VALUES (gen_random_uuid(), :t, :e, 1, CAST(:v AS vector), 'm', '{}', :cur)"), {"t": t, "e": e, "v": _vec(x, 1 - x), "cur": current})
    yield owner
    with owner.begin() as c:
        for sql in clean:
            c.execute(text(sql))
        c.execute(text("DELETE FROM tenants WHERE id IN (:a, :b)"), {"a": A, "b": B})


def _ask(tenant, group, user, vector):
    conn = _engine("APP").connect()
    tx = conn.begin()
    conn.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": tenant})
    try:
        return conn.execute(OTHER_SQL, {"vector": vector, "tenant_id": tenant, "group_id": group, "external_user_id": user}).first()
    finally:
        tx.rollback()
        conn.close()


class TestNearestOtherOnPostgres:
    def test_a_face_in_another_group_of_the_same_tenant_is_found_and_the_same_employee_is_left_out(self, faces):
        """@tc TC-API01-016-P08"""
        row = _ask(A, "g1", "same-1", _vec(1.0, 0.0))
        assert row is not None and row[1] == "other-1" and 0.5 < float(row[2]) <= 1.0

    def test_a_new_photo_of_the_same_employee_is_not_a_duplicate_of_the_old_one(self, faces):
        """@tc TC-API01-016-P09"""
        row = _ask(A, "g2", "other-1", _vec(1.0, 0.0))
        assert row is not None and row[1] == "same-1"  # the only other active, current face; the employee asking is excluded
        assert _ask(A, "g1", "same-1", _vec(0.0, 1.0)) is not None

    def test_an_inactive_employee_and_an_old_template_are_never_returned(self, faces):
        """@tc TC-API01-016-S06"""
        names = set()
        for user, group in (("same-1", "g1"), ("other-1", "g2")):
            row = _ask(A, group, user, _vec(1.0, 0.0))
            names.add(row[1])
        assert names <= {"same-1", "other-1"} and "gone-1" not in names and "old-1" not in names

    def test_another_tenants_face_is_never_returned(self, faces):
        """@tc TC-API01-016-S07"""
        row = _ask(B, "g1", "b-1", _vec(1.0, 0.0))
        assert row is None
        row_a = _ask(A, "g9", "nobody", _vec(1.0, 0.0))
        assert row_a is not None and row_a[1] != "b-1"
