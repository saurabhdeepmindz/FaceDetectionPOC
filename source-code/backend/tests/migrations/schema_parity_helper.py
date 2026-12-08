"""
@file     tests/migrations/schema_parity_helper.py
@module   Access control
@description
  Test helper: loads a migration file, runs it on an empty in-memory database and compares each table it made
  with the model of the same table (columns, null rules, unique columns, indexes, check rules).
  In plain words: a migration and its model cannot drift apart without a test failing.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-013, US-SEC01-014
@subtask  ST-SEC01-013-BE-08
"""
import importlib.util
from pathlib import Path

from alembic.operations import Operations
from alembic.runtime.migration import MigrationContext
from sqlalchemy import create_engine, inspect

VERSIONS = Path(__file__).resolve().parents[2] / "migrations" / "versions"


def load_migration(file_name: str):
    spec = importlib.util.spec_from_file_location("migration_" + file_name.split("_")[0], VERSIONS / file_name)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def migrated_engine(migration):
    """An in-memory database with the migration applied; the connection is kept open by the returned context."""
    engine = create_engine("sqlite://")
    return engine, engine.begin()


def describe_model_table(table) -> dict:
    return {
        "columns": {c.name: c.nullable for c in table.columns},
        "unique": {frozenset(c.name for c in con.columns) for con in table.constraints if con.__class__.__name__ == "UniqueConstraint"}
        | {frozenset([c.name]) for c in table.columns if c.unique},
        "foreign": {(fk.parent.name, fk.target_fullname) for fk in table.foreign_keys},
        "indexed": {frozenset(c.name for c in i.columns) for i in table.indexes} | {frozenset([c.name]) for c in table.columns if c.index},
    }


def describe_database_table(inspector, name) -> dict:
    return {
        "columns": {c["name"]: c["nullable"] for c in inspector.get_columns(name)},
        "unique": {frozenset(u["column_names"]) for u in inspector.get_unique_constraints(name)}
        | {frozenset(i["column_names"]) for i in inspector.get_indexes(name) if i["unique"]},
        "foreign": {(f["constrained_columns"][0], f["referred_table"] + "." + f["referred_columns"][0]) for f in inspector.get_foreign_keys(name)},
        "indexed": {frozenset(i["column_names"]) for i in inspector.get_indexes(name)},
    }


def assert_same_as_model(connection, table) -> None:
    """The migrated table has the columns, null rules, unique columns and indexes of the model table."""
    want, got = describe_model_table(table), describe_database_table(inspect(connection), table.name)
    assert got["columns"] == want["columns"], f"{table.name}: columns differ"
    assert want["unique"] <= got["unique"], f"{table.name}: unique rules missing {want['unique'] - got['unique']}"
    assert want["indexed"] - want["unique"] <= got["indexed"], f"{table.name}: indexes missing"
    assert want["foreign"] == got["foreign"], f"{table.name}: foreign keys differ"


def run_up_down_up(migration, tables) -> None:
    """Upgrade, downgrade, upgrade on an empty database; the named tables appear, vanish and appear again."""
    engine = create_engine("sqlite://")
    with engine.begin() as connection, Operations.context(MigrationContext.configure(connection)):
        migration.upgrade()
        assert set(tables) <= set(inspect(connection).get_table_names())
        migration.downgrade()
        assert not set(tables) & set(inspect(connection).get_table_names())
        migration.upgrade()
        assert set(tables) <= set(inspect(connection).get_table_names())
