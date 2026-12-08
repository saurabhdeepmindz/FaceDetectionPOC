"""
@file     tests/postgres/test_rls_on_postgres.py
@module   Access control
@description
  Proves the PostgreSQL-only SQL of EPIC-SEC-01 on a real PostgreSQL 16: the tenant_isolation policy of RlsHelper,
  the platform role, and the audit_log guards of migration 0003 (no update or delete for the app role).
  In plain words: on a real database a tenant sees only its own rows, no tenant means no rows, and nobody can change
  or delete audit rows except the retention role (delete only).
@author   Deepmindz
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@lld-synced v0.1
@status   built
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-07
@owasp    A01 AC-SEC-PLT-02

Runs only when FDAPI_PG_OWNER_URL, FDAPI_PG_APP_URL, FDAPI_PG_PLATFORM_URL and FDAPI_PG_RETENTION_URL are set
(see backend/conftest.py). Defects DEF-SEC-001 and DEF-SEC-002.
"""
import importlib.util
import os
import uuid
from pathlib import Path

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import DBAPIError

from migrations.rls_helper import RlsHelper

A, B = str(uuid.uuid4()), str(uuid.uuid4())


class _Op:
    """Stands in for alembic `op`: runs each statement on the owner connection."""

    def __init__(self, conn):
        self.conn = conn

    def execute(self, sql):
        self.conn.execute(text(sql))


def _engine(name):
    return create_engine(os.environ[f"FDAPI_PG_{name}_URL"])


def _set_real_audit_log_aside(c):
    """The probe makes its own audit_log; the migrated one is renamed (table, sequence, key) and put back afterwards, so later tests still have it."""
    if c.execute(text("SELECT to_regclass('audit_log')")).scalar() is None:
        return
    c.execute(text("ALTER TABLE audit_log RENAME TO audit_log_real"))
    c.execute(text("ALTER SEQUENCE audit_log_id_seq RENAME TO audit_log_real_id_seq"))
    c.execute(text("ALTER INDEX audit_log_pkey RENAME TO audit_log_real_pkey"))


def _put_real_audit_log_back(c):
    if c.execute(text("SELECT to_regclass('audit_log_real')")).scalar() is None:
        return
    c.execute(text("ALTER TABLE audit_log_real RENAME TO audit_log"))
    c.execute(text("ALTER SEQUENCE audit_log_real_id_seq RENAME TO audit_log_id_seq"))
    c.execute(text("ALTER INDEX audit_log_real_pkey RENAME TO audit_log_pkey"))


@pytest.fixture(scope="module")
def db():
    owner = _engine("OWNER")
    with owner.begin() as c:
        c.execute(text("DROP TABLE IF EXISTS rls_probe CASCADE"))
        _set_real_audit_log_aside(c)
        c.execute(text("CREATE TABLE rls_probe (id serial PRIMARY KEY, tenant_id uuid NULL, note text NOT NULL)"))
        c.execute(text("GRANT SELECT, INSERT, UPDATE ON rls_probe TO fdapi_app, fdapi_platform"))
        c.execute(text("GRANT USAGE ON SEQUENCE rls_probe_id_seq TO fdapi_app, fdapi_platform"))
        RlsHelper().enable_for_table(_Op(c), "rls_probe")
        c.execute(text("INSERT INTO rls_probe (tenant_id, note) VALUES (:a,'a1'),(:a,'a2'),(:b,'b1'),(NULL,'platform user')"), {"a": A, "b": B})
        c.execute(text("CREATE TABLE audit_log (id bigserial PRIMARY KEY, tenant_id uuid, action text, row_mac text)"))
        spec = importlib.util.spec_from_file_location("m0003", Path("migrations/versions/0003_audit_log.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.op = _Op(c)
        mod._guard_rows()
        c.execute(text("GRANT SELECT, INSERT ON audit_log TO fdapi_app"))
        c.execute(text("GRANT USAGE ON SEQUENCE audit_log_id_seq TO fdapi_app"))
        c.execute(text("INSERT INTO audit_log (tenant_id, action, row_mac) VALUES (:a,'x','m')"), {"a": A})
    yield owner
    with owner.begin() as c:
        c.execute(text("DROP TABLE IF EXISTS rls_probe CASCADE"))
        c.execute(text("DROP TABLE IF EXISTS audit_log CASCADE"))
        _put_real_audit_log_back(c)


def _notes(engine, tenant=None):
    with engine.begin() as c:
        if tenant:
            c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": tenant})
        return sorted(r[0] for r in c.execute(text("SELECT note FROM rls_probe")))


class TestRlsOnPostgres:
    def test_tenant_sees_only_its_own_rows(self, db):
        assert _notes(_engine("APP"), A) == ["a1", "a2"]
        assert _notes(_engine("APP"), B) == ["b1"]

    def test_no_tenant_bound_means_no_rows(self, db):
        assert _notes(_engine("APP")) == []

    def test_a_tenant_cannot_write_a_row_for_another_tenant(self, db):
        with pytest.raises(DBAPIError), _engine("APP").begin() as c:
            c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": A})
            c.execute(text("INSERT INTO rls_probe (tenant_id, note) VALUES (:b, 'stolen')"), {"b": B})

    def test_platform_role_sees_every_row_including_platform_users(self, db):
        """DEF-SEC-001: the sign-in lookup of platform users (null tenant) works only as the platform role."""
        assert _notes(_engine("PLATFORM")) == ["a1", "a2", "b1", "platform user"]
        assert "platform user" not in _notes(_engine("APP"), A)


class TestAuditGuardsOnPostgres:
    def test_app_role_cannot_update_audit_rows(self, db):
        with pytest.raises(DBAPIError), _engine("APP").begin() as c:
            c.execute(text("UPDATE audit_log SET action = 'y'"))

    def test_app_role_cannot_delete_audit_rows(self, db):
        with pytest.raises(DBAPIError), _engine("APP").begin() as c:
            c.execute(text("DELETE FROM audit_log"))

    def test_trigger_refuses_an_update_even_by_the_owner(self, db):
        with pytest.raises(DBAPIError, match="cannot be changed"), db.begin() as c:
            c.execute(text("UPDATE audit_log SET action = 'y'"))

    def test_retention_role_may_delete_and_only_delete(self, db):
        r = _engine("RETENTION")
        with pytest.raises(DBAPIError), r.begin() as c:
            c.execute(text("UPDATE audit_log SET action = 'y'"))
        with r.begin() as c:
            assert c.execute(text("DELETE FROM audit_log")).rowcount >= 1
