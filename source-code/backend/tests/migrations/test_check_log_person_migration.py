"""
@file     tests/migrations/test_check_log_person_migration.py
@module   Tenant dashboard
@description
  Tests of migration 0038 (the person and score on the check log).
  In plain words: the chain is right; the two columns appear and go again; an older row stays valid with both empty.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-020
@subtask  ST-TEN01-020-BE-02
"""
from alembic.operations import Operations
from alembic.runtime.migration import MigrationContext
from sqlalchemy import create_engine, inspect

from tests.migrations.schema_parity_helper import load_migration

FILE = "0038_check_log_person.py"


def _open():
    connection = create_engine("sqlite://").connect()
    transaction = connection.begin()
    Operations.context(MigrationContext.configure(connection)).__enter__()
    load_migration("0000_tenants_base.py").upgrade()
    load_migration("0014_check_log.py").upgrade()
    load_migration(FILE).upgrade()
    return connection, transaction


def _columns(connection):
    return {c["name"]: c["nullable"] for c in inspect(connection).get_columns("check_log")}


def test_the_chain_links_0037_to_0038():
    """@tc TC-TEN01-020-C01"""
    m = load_migration(FILE)
    assert (m.revision, m.down_revision) == ("0038", "0037")


def test_up_down_up_and_both_columns_may_be_empty():
    """@tc TC-TEN01-020-C02"""
    connection, transaction = _open()
    try:
        assert _columns(connection)["external_user_id"] is True and _columns(connection)["match_score"] is True
        load_migration(FILE).downgrade()
        assert "external_user_id" not in _columns(connection) and "match_score" not in _columns(connection)
        load_migration(FILE).upgrade()
        assert {"external_user_id", "match_score"} <= set(_columns(connection))
    finally:
        transaction.rollback()
        connection.close()
