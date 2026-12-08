"""
@file     tests/migrations/test_audit_log_migration.py
@module   Audit and logging
@description
  Upgrade, downgrade, upgrade check of migration 0003 on an empty database.
  In plain words: the audit table can be created, removed and created again without error.
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-10
"""
import importlib.util
from pathlib import Path

from alembic.migration import MigrationContext
from alembic.operations import Operations
from sqlalchemy import create_engine, inspect

MIGRATION = Path(__file__).resolve().parents[2] / "migrations" / "versions" / "0003_audit_log.py"
EXPECTED = {"id", "tenant_id", "actor", "action", "target", "result", "details", "created_at", "row_mac"}


def _load():
    spec = importlib.util.spec_from_file_location("migration_0003", MIGRATION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _tables(engine):
    return set(inspect(engine).get_table_names())


def test_upgrade_downgrade_upgrade_on_empty_database():
    """
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-10
    In plain words: create the audit table, remove it, create it again; each step works on an empty database.
    """
    migration = _load()
    engine = create_engine("sqlite://")
    with engine.begin() as connection, Operations.context(MigrationContext.configure(connection)):
        migration.upgrade()
        assert "audit_log" in inspect(connection).get_table_names()
        columns = {c["name"] for c in inspect(connection).get_columns("audit_log")}
        assert columns == EXPECTED
        migration.downgrade()
        assert "audit_log" not in inspect(connection).get_table_names()
        migration.upgrade()
        assert "audit_log" in inspect(connection).get_table_names()


def test_revision_ids_are_set():
    """
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-10
    In plain words: the migration names itself and its parent so the chain of migrations is in order.
    """
    migration = _load()
    assert migration.revision == "0003"
    assert migration.down_revision == "0002"
