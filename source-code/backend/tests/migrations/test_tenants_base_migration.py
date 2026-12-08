"""
@file     tests/migrations/test_tenants_base_migration.py
@module   Data and migrations
@description
  Test of migration 0000: upgrade, downgrade, upgrade on an empty database, and the status check.
  In plain words: the tenants table is made, removed and made again; a status outside the three is refused by the database.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/migrations/test_tenants_base_migration.py
@lld-synced v0.1
@status   built
@story    US-SEC01-009
@subtask  ST-SEC01-009-BE-06
"""
import importlib.util
from pathlib import Path

import pytest
from alembic.operations import Operations
from alembic.runtime.migration import MigrationContext
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.exc import IntegrityError

MIGRATION = Path(__file__).resolve().parents[2] / "migrations" / "versions" / "0000_tenants_base.py"
ID = "11111111-1111-4111-8111-111111111111"


def _load():
    spec = importlib.util.spec_from_file_location("migration_0000", MIGRATION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_upgrade_downgrade_upgrade_on_an_empty_database():
    """
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-06
    In plain words: the tenants table is created, removed and created again; each step works on an empty database.
    """
    migration = _load()
    engine = create_engine("sqlite://")
    with engine.begin() as connection, Operations.context(MigrationContext.configure(connection)):
        migration.upgrade()
        assert "tenants" in inspect(connection).get_table_names()
        assert {c["name"] for c in inspect(connection).get_columns("tenants")} == {"id", "name", "status", "created_at"}
        migration.downgrade()
        assert "tenants" not in inspect(connection).get_table_names()
        migration.upgrade()
        assert "tenants" in inspect(connection).get_table_names()


def test_the_chain_starts_here():
    """
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-06
    In plain words: this is the first migration: no parent.
    """
    migration = _load()
    assert (migration.revision, migration.down_revision) == ("0000", None)


@pytest.mark.parametrize("status", ["active", "suspended", "offboarded"])
def test_the_three_statuses_are_accepted(status):
    """
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-06
    """
    engine = create_engine("sqlite://")
    with engine.begin() as connection, Operations.context(MigrationContext.configure(connection)):
        _load().upgrade()
        connection.execute(text("insert into tenants (id, name, status) values (:i, 'Acme', :s)"), {"i": ID, "s": status})


@pytest.mark.parametrize("status", ["deleted", "ACTIVE", "", "pending", "active "])
def test_any_other_status_is_refused_by_the_database(status):
    """
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-06
    In plain words: even code that skips the policy cannot store a status that is not in the table of the policy.
    """
    engine = create_engine("sqlite://")
    with engine.begin() as connection, Operations.context(MigrationContext.configure(connection)):
        _load().upgrade()
        with pytest.raises(IntegrityError):
            connection.execute(text("insert into tenants (id, name, status) values (:i, 'Acme', :s)"), {"i": ID, "s": status})


def test_the_default_status_is_active():
    """
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-06
    """
    engine = create_engine("sqlite://")
    with engine.begin() as connection, Operations.context(MigrationContext.configure(connection)):
        _load().upgrade()
        connection.execute(text("insert into tenants (id, name) values (:i, 'Acme')"), {"i": ID})
        assert connection.execute(text("select status from tenants")).scalar_one() == "active"
