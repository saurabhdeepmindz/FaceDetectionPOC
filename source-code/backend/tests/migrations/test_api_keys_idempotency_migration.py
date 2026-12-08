"""
@file     tests/migrations/test_api_keys_idempotency_migration.py
@module   Access control
@description
  Supporting test of migration 0002: upgrade, downgrade, upgrade on an empty database; the tables match their models.
  In plain words: the api_keys and idempotency_keys tables are made, removed and made again, and look like their models.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-013, US-SEC01-010
@subtask  ST-SEC01-013-BE-08
"""
import uuid

import pytest
from alembic.operations import Operations
from alembic.runtime.migration import MigrationContext
from sqlalchemy import create_engine, text
from sqlalchemy.exc import IntegrityError

from libs.api_keys.models.api_key_model import ApiKeyModel
from libs.database.models.idempotency_key_model import IdempotencyKeyModel
from tests.migrations.schema_parity_helper import assert_same_as_model, load_migration, run_up_down_up

FILE = "0002_api_keys_and_idempotency.py"
TENANT = "11111111-1111-4111-8111-111111111111"


def _open():
    engine = create_engine("sqlite://")
    connection = engine.connect()
    transaction = connection.begin()
    Operations.context(MigrationContext.configure(connection)).__enter__()
    load_migration(FILE).upgrade()
    return connection, transaction


def test_upgrade_downgrade_upgrade_on_an_empty_database():
    """
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-08
    In plain words: each step works on an empty database.
    """
    run_up_down_up(load_migration(FILE), ["api_keys", "idempotency_keys"])


def test_the_chain_links_0001_to_0002_to_0003():
    """
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-08
    """
    migration = load_migration(FILE)
    assert (migration.revision, migration.down_revision) == ("0002", "0001")
    assert load_migration("0003_audit_log.py").down_revision == "0002"


@pytest.mark.parametrize("model", [ApiKeyModel, IdempotencyKeyModel])
def test_each_table_matches_its_model(model):
    """
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-08
    In plain words: columns, null rules, unique rules and indexes equal the model's.
    """
    connection, transaction = _open()
    try:
        assert_same_as_model(connection, model.__table__)
    finally:
        transaction.rollback()
        connection.close()


def test_no_column_of_api_keys_can_hold_the_key_itself():
    """
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-08
    @owasp A02 AC-SEC-PLT-07
    In plain words: the table has only the public id and the hash of the key.
    """
    connection, transaction = _open()
    try:
        from sqlalchemy import inspect

        names = {c["name"] for c in inspect(connection).get_columns("api_keys")}
        assert {"key_id", "key_hash"} <= names
        assert not [n for n in names if n in {"key", "secret", "api_key", "raw_key"}]
    finally:
        transaction.rollback()
        connection.close()


def test_the_database_refuses_an_unknown_key_status_and_a_repeated_key_id():
    """
    @story US-SEC01-013
    @subtask ST-SEC01-013-BE-08
    """
    connection, transaction = _open()
    try:
        row = "insert into api_keys (id, tenant_id, key_id, key_hash, status) values (:i, :t, :k, :h, :s)"
        connection.execute(text(row), {"i": str(uuid.uuid4()), "t": TENANT, "k": "k1", "h": "a" * 64, "s": "active"})
        with pytest.raises(IntegrityError):
            connection.execute(text(row), {"i": str(uuid.uuid4()), "t": TENANT, "k": "k2", "h": "b" * 64, "s": "deleted"})
    finally:
        transaction.rollback()
        connection.close()
    connection, transaction = _open()
    try:
        connection.execute(text(row), {"i": str(uuid.uuid4()), "t": TENANT, "k": "k1", "h": "a" * 64, "s": "active"})
        with pytest.raises(IntegrityError):
            connection.execute(text(row), {"i": str(uuid.uuid4()), "t": TENANT, "k": "k1", "h": "c" * 64, "s": "active"})
    finally:
        transaction.rollback()
        connection.close()


def test_a_key_repeated_for_the_same_tenant_is_refused_but_not_for_another_tenant():
    """
    @story US-SEC01-010
    @subtask ST-SEC01-013-BE-08
    @owasp A04 AC-SEC-PLT-20
    In plain words: the idempotency key is unique per tenant.
    """
    connection, transaction = _open()
    try:
        row = ("insert into idempotency_keys (id, tenant_id, key, request_hash, status, expires_at) "
               "values (:i, :t, :k, :h, 'done', '2026-12-08 00:00:00')")
        other = "22222222-2222-4222-8222-222222222222"
        connection.execute(text(row), {"i": str(uuid.uuid4()), "t": TENANT, "k": "same", "h": "a" * 64})
        connection.execute(text(row), {"i": str(uuid.uuid4()), "t": other, "k": "same", "h": "a" * 64})
        with pytest.raises(IntegrityError):
            connection.execute(text(row), {"i": str(uuid.uuid4()), "t": TENANT, "k": "same", "h": "b" * 64})
    finally:
        transaction.rollback()
        connection.close()
