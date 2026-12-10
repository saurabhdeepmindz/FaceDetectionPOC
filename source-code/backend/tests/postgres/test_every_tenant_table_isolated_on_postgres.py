"""
@file     tests/postgres/test_every_tenant_table_isolated_on_postgres.py
@module   Access control
@description
  Runs against PostgreSQL after all migrations: every table that has a tenant column has row-level security switched on and forced, a policy that compares the row's tenant with the tenant of the session, and a platform-role policy; the app role may read nothing without a tenant and sees nothing of another tenant.
  In plain words: a table added later without tenant isolation fails this test, so one tenant can never see another tenant's records because somebody forgot a rule.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-014
@subtask  ST-PLT01-014-IN-02
@owasp    A01
"""
import os
import uuid

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import ProgrammingError

pytestmark = pytest.mark.skipif("FDAPI_PG_OWNER_URL" not in os.environ, reason="needs the PostgreSQL gate")
# Tables that hold a tenant column on purpose without the usual isolation, each with its reason.
NOT_ISOLATED: dict[str, str] = {
    "api_keys": "the device API finds the tenant FROM the key, so the key row is read before any tenant is known; the table keeps only the hash of a key, never the key",
}


def _engine(name):
    return create_engine(os.environ[f"FDAPI_PG_{name}_URL"].strip())


def _tenant_tables(conn):
    rows = conn.execute(text(
        "SELECT c.relname, c.relrowsecurity, c.relforcerowsecurity FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace "
        "JOIN pg_attribute a ON a.attrelid = c.oid AND a.attname = 'tenant_id' AND NOT a.attisdropped "
        "WHERE n.nspname = 'public' AND c.relkind = 'r' ORDER BY c.relname")).all()
    return rows


class TestEveryTenantTableIsolated:
    def test_at_least_the_known_tables_are_found(self):
        with _engine("OWNER").connect() as c:
            names = {r[0] for r in _tenant_tables(c)}
        assert {"employees", "face_templates", "check_log", "devices", "api_keys"} <= names

    def test_every_tenant_table_has_forced_row_level_security(self):
        with _engine("OWNER").connect() as c:
            bad = [r[0] for r in _tenant_tables(c) if r[0] not in NOT_ISOLATED and not (r[1] and r[2])]
        assert bad == [], f"tables with a tenant column but no forced row-level security: {bad}"

    def test_every_tenant_table_has_a_policy_on_the_session_tenant_and_a_platform_policy(self):
        with _engine("OWNER").connect() as c:
            tables = [r[0] for r in _tenant_tables(c) if r[0] not in NOT_ISOLATED]
            missing, no_platform = [], []
            for t in tables:
                pol = c.execute(text("SELECT polname, pg_get_expr(polqual, polrelid), pg_get_expr(polwithcheck, polrelid), polroles::regrole[]::text FROM pg_policy WHERE polrelid = CAST(:t AS regclass)"), {"t": t}).all()
                if not any("app.tenant_id" in (p[1] or "") for p in pol):
                    missing.append(t)
                if not any("fdapi_platform" in (p[3] or "") for p in pol):
                    no_platform.append(t)
        assert missing == [], f"no policy on the session tenant: {missing}"
        assert no_platform == [], f"no platform-role policy: {no_platform}"

    def test_the_app_role_reads_nothing_without_a_tenant_and_nothing_of_another_tenant(self):
        with _engine("OWNER").connect() as c:
            tables = [r[0] for r in _tenant_tables(c) if r[0] not in NOT_ISOLATED]
        other = str(uuid.uuid4())
        leaks = []
        engine = _engine("APP")
        for t in tables:
            try:  # a table the app role may not read at all is isolated more strongly than a policy does
                with engine.begin() as c:
                    if c.execute(text(f'SELECT count(*) FROM "{t}"')).scalar() != 0:
                        leaks.append((t, "no tenant"))
                    c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": other})
                    if c.execute(text(f'SELECT count(*) FROM "{t}" WHERE tenant_id <> CAST(:t AS uuid)'), {"t": other}).scalar() != 0:
                        leaks.append((t, "other tenant"))
            except ProgrammingError as e:
                if "permission denied" not in str(e):
                    raise
        assert leaks == [], f"rows visible across tenants: {leaks}"

    def test_the_one_listed_exception_keeps_only_a_hash_of_the_key(self):
        assert set(NOT_ISOLATED) == {"api_keys"}
        with _engine("OWNER").connect() as c:
            cols = {r[0] for r in c.execute(text("SELECT column_name FROM information_schema.columns WHERE table_name = 'api_keys'"))}
        assert "key_hash" in cols
        assert not cols & {"key", "secret", "key_value", "plaintext", "api_key"}
