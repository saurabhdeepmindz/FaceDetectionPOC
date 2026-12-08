"""
@file     tests/postgres/test_biometrics_on_postgres.py
@module   Device API: enrolment
@description
  Runs against a real PostgreSQL 16 with pgvector after migration 0011: tenant lock on faces, one current face, size check, nearest search.
  In plain words: a tenant never sees another tenant's faces, even when the search forgets its filter.
@story    US-API02-004, US-API01-004
@subtask  ST-API01-004-BE-11
"""
import os
import uuid

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import DBAPIError

from libs.recognition.repositories.vector_search.database import vector_text

A, B = str(uuid.uuid4()), str(uuid.uuid4())
EA, EB = str(uuid.uuid4()), str(uuid.uuid4())


def _engine(name):
    return create_engine(os.environ[f"FDAPI_PG_{name}_URL"])


def _vec(first: float) -> str:
    return vector_text((first,) + (0.0,) * 511)


@pytest.fixture(scope="module")
def faces():
    owner = _engine("OWNER")
    with owner.begin() as c:
        c.execute(text("DELETE FROM face_templates"))
        c.execute(text("DELETE FROM employees"))
        c.execute(text("DELETE FROM tenants WHERE id IN (:a, :b)"), {"a": A, "b": B})
        for t in (A, B):
            c.execute(text("INSERT INTO tenants (id, name) VALUES (:t, 'x')"), {"t": t})
        for e, t, u in ((EA, A, "a-1"), (EB, B, "b-1")):
            c.execute(text("INSERT INTO employees (id, tenant_id, group_id, external_user_id, full_name, metadata) VALUES (:e, :t, 'g', :u, 'N', '{}')"),
                      {"e": e, "t": t, "u": u})
            c.execute(text("INSERT INTO face_templates (id, tenant_id, employee_id, version, embedding, model_version, quality, is_current) "
                           "VALUES (gen_random_uuid(), :t, :e, 1, CAST(:v AS vector), 'm', '{}', true)"), {"t": t, "e": e, "v": _vec(1.0)})
    yield owner
    with owner.begin() as c:
        c.execute(text("DELETE FROM face_templates"))
        c.execute(text("DELETE FROM employees"))
        c.execute(text("DELETE FROM tenants WHERE id IN (:a, :b)"), {"a": A, "b": B})


def _app(tenant):
    c = _engine("APP").connect()
    t = c.begin()
    if tenant:
        c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": tenant})
    return c, t


class TestBiometricsOnPostgres:
    def test_rls_returns_only_the_tenants_faces_even_without_the_filter(self, faces):
        """
        @tc TC-API02-004-S01
        @story US-API02-004
        @owasp A01 AC-SEC-API-02-20
        """
        c, t = _app(A)
        try:
            rows = c.execute(text("SELECT e.external_user_id FROM face_templates t JOIN employees e ON e.id = t.employee_id "
                                  "ORDER BY t.embedding <=> CAST(:v AS vector) LIMIT 10"), {"v": _vec(1.0)}).all()
        finally:
            t.rollback()
            c.close()
        assert [r[0] for r in rows] == ["a-1"]

    def test_no_tenant_bound_means_no_faces(self, faces):
        c, t = _app(None)
        try:
            assert c.execute(text("SELECT count(*) FROM face_templates")).scalar_one() == 0
            assert c.execute(text("SELECT count(*) FROM employees")).scalar_one() == 0
        finally:
            t.rollback()
            c.close()

    def test_a_tenant_cannot_write_a_face_for_another_tenant(self, faces):
        c, t = _app(A)
        try:
            with pytest.raises(DBAPIError):
                c.execute(text("INSERT INTO face_templates (id, tenant_id, employee_id, version, embedding, model_version, quality, is_current) "
                               "VALUES (gen_random_uuid(), :b, :e, 9, CAST(:v AS vector), 'm', '{}', false)"), {"b": B, "e": EB, "v": _vec(1.0)})
        finally:
            t.rollback()
            c.close()

    def test_second_current_face_for_one_person_is_refused(self, faces):
        with pytest.raises(DBAPIError), faces.begin() as c:
            c.execute(text("INSERT INTO face_templates (id, tenant_id, employee_id, version, embedding, model_version, quality, is_current) "
                           "VALUES (gen_random_uuid(), :t, :e, 2, CAST(:v AS vector), 'm', '{}', true)"), {"t": A, "e": EA, "v": _vec(0.5)})

    def test_a_vector_of_the_wrong_size_is_refused_by_the_database(self, faces):
        with pytest.raises(DBAPIError), faces.begin() as c:
            c.execute(text("INSERT INTO face_templates (id, tenant_id, employee_id, version, embedding, model_version, quality, is_current) "
                           "VALUES (gen_random_uuid(), :t, :e, 3, CAST('[1,2,3]' AS vector), 'm', '{}', false)"), {"t": A, "e": EA})

    def test_the_search_index_exists_and_the_outside_id_is_unique_per_tenant_and_group(self, faces):
        with faces.begin() as c:
            names = {r[0] for r in c.execute(text("SELECT indexname FROM pg_indexes WHERE tablename = 'face_templates'"))}
        assert "ix_face_templates_embedding" in names
        with pytest.raises(DBAPIError), faces.begin() as c:
            c.execute(text("INSERT INTO employees (id, tenant_id, group_id, external_user_id, full_name, metadata) VALUES (gen_random_uuid(), :t, 'g', 'a-1', 'N', '{}')"), {"t": A})


class TestTwoCallsAtTheSameMoment:
    def test_two_creations_of_the_same_new_id_leave_exactly_one_employee(self, faces):
        """
        @tc TC-API01-014-S05
        @story US-API01-014
        @owasp A04 AC-SEC-API-01-15
        The second insert waits for the first transaction and then fails on the unique key, so one row remains.
        """
        import threading

        insert = text("INSERT INTO employees (id, tenant_id, group_id, external_user_id, full_name, metadata) VALUES (gen_random_uuid(), :t, 'race', 'new-1', 'N', '{}')")
        first, second = faces.connect(), faces.connect()
        t1, outcome = first.begin(), {}
        first.execute(insert, {"t": A})

        def late():
            t2 = second.begin()
            try:
                second.execute(insert, {"t": A})
                t2.commit()
                outcome["second"] = "inserted"
            except DBAPIError:
                t2.rollback()
                outcome["second"] = "refused"

        worker = threading.Thread(target=late)
        worker.start()
        worker.join(timeout=0.5)
        assert worker.is_alive(), "the second insert must wait for the first transaction"
        t1.commit()
        worker.join(timeout=10)
        first.close()
        second.close()
        assert outcome == {"second": "refused"}
        with faces.begin() as c:
            assert c.execute(text("SELECT count(*) FROM employees WHERE group_id = 'race'")).scalar_one() == 1
            c.execute(text("DELETE FROM employees WHERE group_id = 'race'"))
