"""
@file     tests/migrations/test_row_level_security_migration.py
@module   Access control
@description
  Upgrade, downgrade, upgrade check of migration 0004 (row-level security) and its place in the chain.
  In plain words: the tenant lock is switched on for every tenant table and off again; SQLite has no such lock, so it
  is skipped there and the PostgreSQL statements are checked through a recording stand-in.
@story    US-SEC01-002
@subtask  ST-SEC01-002-BE-10
"""
import importlib.util
from pathlib import Path

import pytest
from alembic.migration import MigrationContext
from alembic.operations import Operations
from sqlalchemy import create_engine, inspect, text

VERSIONS = Path(__file__).resolve().parents[2] / "migrations" / "versions"


def _load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, VERSIONS / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Recorder:
    """Stands in for alembic `op`: keeps every SQL text handed to `execute`."""

    def __init__(self):
        self.sql = []

    def execute(self, statement):
        self.sql.append(str(statement))


@pytest.fixture
def migration():
    return _load("migration_0004", "0004_row_level_security.py")


def test_revision_ids_form_the_chain(migration):
    """
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-10
    In plain words: 0004 follows 0003, which follows 0002.
    """
    audit = _load("migration_0003", "0003_audit_log.py")
    assert (migration.revision, migration.down_revision) == ("0004", "0003")
    assert (audit.revision, audit.down_revision) == ("0003", "0002")


def test_upgrade_downgrade_upgrade_on_empty_sqlite_database(migration):
    """
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-10
    In plain words: on SQLite (no row-level security) each step runs without error and leaves the tables alone.
    """
    engine = create_engine("sqlite://")
    with engine.begin() as connection, Operations.context(MigrationContext.configure(connection)):
        connection.execute(text("CREATE TABLE audit_log (id INTEGER PRIMARY KEY, tenant_id TEXT)"))
        for step in (migration.upgrade, migration.downgrade, migration.upgrade):
            step()
        assert "audit_log" in inspect(connection).get_table_names()


def test_postgres_upgrade_locks_every_tenant_table(migration, monkeypatch):
    """
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-10
    In plain words: on PostgreSQL every tenant table gets row-level security forced on and the tenant policy.
    """
    recorder = Recorder()
    monkeypatch.setattr(migration, "op", recorder)
    monkeypatch.setattr(migration, "_is_postgres", lambda: True)
    migration.upgrade()
    assert "audit_log" in migration.TENANT_TABLES and "admin_users" in migration.TENANT_TABLES
    for table in migration.TENANT_TABLES:
        assert f"ALTER TABLE {table} FORCE ROW LEVEL SECURITY" in recorder.sql
        assert any(s.startswith(f"CREATE POLICY tenant_isolation ON {table} ") for s in recorder.sql)


def test_postgres_downgrade_removes_every_policy(migration, monkeypatch):
    """
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-10
    In plain words: the downgrade drops the policies and switches row-level security off for each table.
    """
    recorder = Recorder()
    monkeypatch.setattr(migration, "op", recorder)
    monkeypatch.setattr(migration, "_is_postgres", lambda: True)
    migration.downgrade()
    for table in migration.TENANT_TABLES:
        assert f"DROP POLICY IF EXISTS tenant_isolation ON {table}" in recorder.sql
        assert f"ALTER TABLE {table} DISABLE ROW LEVEL SECURITY" in recorder.sql


def test_sqlite_path_sends_no_statement(migration, monkeypatch):
    """
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-10
    In plain words: when the database is not PostgreSQL nothing is executed.
    """
    recorder = Recorder()
    monkeypatch.setattr(migration, "op", recorder)
    monkeypatch.setattr(migration, "_is_postgres", lambda: False)
    migration.upgrade()
    migration.downgrade()
    assert recorder.sql == []


def test_every_table_named_for_row_level_security_is_made_by_an_earlier_migration():
    """
    @story US-SEC01-002
    @subtask ST-SEC01-002-BE-10
    DEF-SEC-006: a name in TENANT_TABLES that no migration makes would fail on PostgreSQL; SQLite skips this step, so
    the names are checked against the tables the earlier migrations create.
    """
    from alembic.operations import Operations
    from alembic.runtime.migration import MigrationContext
    from sqlalchemy import create_engine, inspect

    from tests.migrations.schema_parity_helper import load_migration

    engine = create_engine("sqlite://")
    with engine.begin() as connection, Operations.context(MigrationContext.configure(connection)):
        for name in ("0000_tenants_base.py", "0001_accounts_tables.py", "0002_api_keys_and_idempotency.py", "0003_audit_log.py"):
            load_migration(name).upgrade()
        made = set(inspect(connection).get_table_names())
    migration = load_migration("0004_row_level_security.py")
    assert set(migration.TENANT_TABLES) <= made, set(migration.TENANT_TABLES) - made
