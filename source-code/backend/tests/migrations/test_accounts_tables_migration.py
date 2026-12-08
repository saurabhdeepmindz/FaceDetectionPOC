"""
@file     tests/migrations/test_accounts_tables_migration.py
@module   Access control
@description
  Supporting test of migration 0001: upgrade, downgrade, upgrade on an empty database; every account table matches its model.
  In plain words: the five account tables are made, removed and made again, and look like their models, links to tenants included.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-014, US-SEC01-015, US-SEC01-016
@subtask  ST-SEC01-014-BE-12
"""
import uuid

import pytest
from alembic.operations import Operations
from alembic.runtime.migration import MigrationContext
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.exc import IntegrityError

from libs.accounts.models.admin_session_model import AdminSessionModel
from libs.accounts.models.admin_user_model import AdminUserModel
from libs.accounts.models.invitation_link_model import InvitationLinkModel
from libs.accounts.models.mfa_factor_model import MfaFactorModel
from libs.accounts.models.password_history_model import PasswordHistoryModel
from tests.migrations.schema_parity_helper import assert_same_as_model, load_migration, run_up_down_up

FILE = "0001_accounts_tables.py"
MODELS = [AdminUserModel, AdminSessionModel, MfaFactorModel, PasswordHistoryModel, InvitationLinkModel]
USER = str(uuid.uuid4())


def _open():
    engine = create_engine("sqlite://")
    connection = engine.connect()
    transaction = connection.begin()
    Operations.context(MigrationContext.configure(connection)).__enter__()
    load_migration(FILE).upgrade()
    return connection, transaction


def _insert_user(connection, name="a@example.test"):
    connection.execute(text("insert into admin_users (id, username, password_hash, role_code) values (:i, :u, :h, 'PLATFORM_SUPER_ADMIN')"),
                       {"i": USER if name == "a@example.test" else str(uuid.uuid4()), "u": name, "h": "$argon2id$x"})


def test_upgrade_downgrade_upgrade_on_an_empty_database():
    """
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-12
    In plain words: each step works on an empty database.
    """
    run_up_down_up(load_migration(FILE), [m.__tablename__ for m in MODELS])


def test_the_chain_links_0000_to_0001_to_0002():
    """
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-12
    """
    migration = load_migration(FILE)
    assert (migration.revision, migration.down_revision) == ("0001", "0000")
    assert load_migration("0002_api_keys_and_idempotency.py").down_revision == "0001"


@pytest.mark.parametrize("model", MODELS, ids=lambda m: m.__tablename__)
def test_each_table_matches_its_model(model):
    """
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-12
    In plain words: columns, null rules, unique rules, indexes and links to other tables equal the model's.
    """
    connection, transaction = _open()
    try:
        assert_same_as_model(connection, model.__table__)
    finally:
        transaction.rollback()
        connection.close()


def test_a_second_user_with_the_same_name_is_refused():
    """
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-12
    """
    connection, transaction = _open()
    try:
        _insert_user(connection)
        with pytest.raises(IntegrityError):
            connection.execute(text("insert into admin_users (id, username, password_hash, role_code) values (:i, 'a@example.test', 'x', 'R')"),
                               {"i": str(uuid.uuid4())})
    finally:
        transaction.rollback()
        connection.close()


def test_defaults_of_a_new_user_are_active_and_zero_failures():
    """
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-12
    """
    connection, transaction = _open()
    try:
        _insert_user(connection)
        row = connection.execute(text("select status, failed_count, locked_at from admin_users")).one()
        assert (row[0], row[1], row[2]) == ("active", 0, None)
    finally:
        transaction.rollback()
        connection.close()


def test_the_database_refuses_an_unknown_link_purpose_and_a_repeated_token_hash():
    """
    @story US-SEC01-014
    @subtask ST-SEC01-014-BE-12
    """
    connection, transaction = _open()
    try:
        _insert_user(connection)
        row = ("insert into invitation_links (id, user_id, purpose, token_hash, expires_at) "
               "values (:i, :u, :p, :h, '2026-12-14 00:00:00')")
        connection.execute(text(row), {"i": str(uuid.uuid4()), "u": USER, "p": "reset", "h": "a" * 64})
        with pytest.raises(IntegrityError):
            connection.execute(text(row), {"i": str(uuid.uuid4()), "u": USER, "p": "reset", "h": "a" * 64})
    finally:
        transaction.rollback()
        connection.close()
    connection, transaction = _open()
    try:
        _insert_user(connection)
        with pytest.raises(IntegrityError):
            connection.execute(text(row), {"i": str(uuid.uuid4()), "u": USER, "p": "admin", "h": "b" * 64})
    finally:
        transaction.rollback()
        connection.close()


def test_one_second_factor_per_user():
    """
    @story US-SEC01-016
    @subtask ST-SEC01-014-BE-12
    """
    connection, transaction = _open()
    try:
        _insert_user(connection)
        row = "insert into mfa_factors (id, user_id, secret_encrypted) values (:i, :u, 'sealed')"
        connection.execute(text(row), {"i": str(uuid.uuid4()), "u": USER})
        with pytest.raises(IntegrityError):
            connection.execute(text(row), {"i": str(uuid.uuid4()), "u": USER})
    finally:
        transaction.rollback()
        connection.close()


def test_the_tables_hold_no_plain_credential_column():
    """
    @story US-SEC01-013
    @subtask ST-SEC01-014-BE-12
    @owasp A02 AC-SEC-PLT-07
    """
    connection, transaction = _open()
    try:
        names = {t: {c["name"] for c in inspect(connection).get_columns(t)} for t in inspect(connection).get_table_names()}
        for table, columns in names.items():
            assert not columns & {"password", "token", "refresh_token", "access_token", "secret", "mfa_secret", "seed"}, table
    finally:
        transaction.rollback()
        connection.close()
