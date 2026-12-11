"""
@file     tests/migrations/test_group_gate_limits_migration.py
@module   Presence gate
@description
  Migration 0037 on SQLite: the chain, up and down, the table against its model and the one-row-per-group rule.
  In plain words: the table of group gate limits is made, removed and made again, matches its model, and two rows for one group of one tenant are refused.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R122)
@lld-synced v0.1
@status   built
@story    US-API04-003
@subtask  ST-API04-003-BE-10
"""
import uuid

import pytest
from alembic.operations import Operations
from alembic.runtime.migration import MigrationContext
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.exc import IntegrityError

from libs.policy.models.group_gate_limit_model import GroupGateLimitModel
from tests.migrations.schema_parity_helper import assert_same_as_model, load_migration

FILE = "0037_group_gate_limits.py"


def _open():
    connection = create_engine("sqlite://").connect()
    transaction = connection.begin()
    Operations.context(MigrationContext.configure(connection)).__enter__()
    load_migration("0000_tenants_base.py").upgrade()
    load_migration(FILE).upgrade()
    return connection, transaction


def test_the_chain_links_0036_to_0037():
    """@tc TC-API04-003-C01"""
    m = load_migration(FILE)
    assert (m.revision, m.down_revision) == ("0037", "0036")


def test_up_down_up():
    """@tc TC-API04-003-C02"""
    connection, transaction = _open()
    try:
        load_migration(FILE).downgrade()
        assert "group_gate_limits" not in inspect(connection).get_table_names()
        load_migration(FILE).upgrade()
        assert "group_gate_limits" in inspect(connection).get_table_names()
    finally:
        transaction.rollback()
        connection.close()


def test_the_table_matches_its_model():
    """@tc TC-API04-003-C03"""
    connection, transaction = _open()
    try:
        assert_same_as_model(connection, GroupGateLimitModel.__table__)
    finally:
        transaction.rollback()
        connection.close()


def test_one_row_for_a_group_of_a_tenant():
    """@tc TC-API04-003-C04"""
    connection, transaction = _open()
    try:
        tenant = str(uuid.uuid4())
        connection.execute(text("insert into tenants (id, name) values (:i, 'x')"), {"i": tenant})
        row = "insert into group_gate_limits (id, tenant_id, group_id, limits, updated_by) values (:i, :t, 'main', '{}', 'u')"
        connection.execute(text(row), {"i": str(uuid.uuid4()), "t": tenant})
        with pytest.raises(IntegrityError):
            connection.execute(text(row), {"i": str(uuid.uuid4()), "t": tenant})
    finally:
        transaction.rollback()
        connection.close()
