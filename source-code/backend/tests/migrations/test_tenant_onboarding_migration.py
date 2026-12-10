"""
@file     tests/migrations/test_tenant_onboarding_migration.py
@module   Platform tenants
@description
  Tests of migration 0016.
  In plain words: up, down, up; tables equal their models; the short code and the number are unique; the four link purposes are accepted.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none (pulled forward from the PLT-01 migration card; change-list item 113)
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-09
"""
import uuid

import pytest
from alembic.operations import Operations
from alembic.runtime.migration import MigrationContext
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.exc import IntegrityError

from libs.tenants.models.tenant_limits_model import TenantLimitsModel
from libs.tenants.models.tenant_model import TenantModel
from tests.migrations.schema_parity_helper import assert_same_as_model, load_migration

CHAIN = ("0000_tenants_base.py", "0001_accounts_tables.py", "0013_tenants_sandbox_flag.py")
FILE = "0016_tenant_onboarding.py"


def _open():
    """An in-memory database with the migrations this one needs, then this one."""
    engine = create_engine("sqlite://")
    connection = engine.connect()
    transaction = connection.begin()
    Operations.context(MigrationContext.configure(connection)).__enter__()
    for name in (*CHAIN, FILE):
        load_migration(name).upgrade()
    connection.execute(text("alter table tenants add column keep_months integer not null default 12"))  # migration 0032 (its check constraint needs PostgreSQL; the PostgreSQL gate runs the real one)
    connection.execute(text("alter table tenants add column purged_at timestamp"))  # migration 0035 (its purge function needs PostgreSQL; the PostgreSQL gate runs the real one)
    return connection, transaction


def _tenant(connection, code, number=None):
    connection.execute(text("insert into tenants (id, name, short_code, display_no) values (:i, 'x', :c, :n)"), {"i": str(uuid.uuid4()), "c": code, "n": number})


def test_the_chain_links_0015_to_0016():
    """@story US-PLT01-001  @subtask ST-PLT01-001-BE-09"""
    migration = load_migration(FILE)
    assert (migration.revision, migration.down_revision) == ("0016", "0015")


def test_upgrade_downgrade_upgrade_on_a_database_with_the_earlier_tables():
    """@story US-PLT01-001  @subtask ST-PLT01-001-BE-09"""
    connection, transaction = _open()
    try:
        migration = load_migration(FILE)
        assert "tenant_limits" in inspect(connection).get_table_names()
        migration.downgrade()
        assert "tenant_limits" not in inspect(connection).get_table_names()
        assert "short_code" not in {c["name"] for c in inspect(connection).get_columns("tenants")}
        migration.upgrade()
        assert "tenant_limits" in inspect(connection).get_table_names()
        assert "short_code" in {c["name"] for c in inspect(connection).get_columns("tenants")}
    finally:
        transaction.rollback()
        connection.close()


@pytest.mark.parametrize("model", [TenantModel, TenantLimitsModel], ids=lambda m: m.__tablename__)
def test_each_table_matches_its_model(model):
    """@story US-PLT01-001  @subtask ST-PLT01-001-BE-09"""
    connection, transaction = _open()
    try:
        assert_same_as_model(connection, model.__table__)
    finally:
        transaction.rollback()
        connection.close()


def test_a_short_code_is_unique_in_any_letter_case_and_a_number_is_unique():
    """@story US-PLT01-001  @subtask ST-PLT01-001-BE-09"""
    connection, transaction = _open()
    try:
        _tenant(connection, "ALPHA", 1)
        for code, number in (("alpha", 2), ("Alpha", 3), ("BETA", 1)):
            with pytest.raises(IntegrityError):
                _tenant(connection, code, number)
    finally:
        transaction.rollback()
        connection.close()


def test_tenants_without_a_code_or_number_may_repeat_the_empty_value():
    """@story US-PLT01-001  @subtask ST-PLT01-001-BE-09"""
    connection, transaction = _open()
    try:
        _tenant(connection, None)
        _tenant(connection, None)
        assert connection.execute(text("select count(*) from tenants")).scalar() == 2
    finally:
        transaction.rollback()
        connection.close()


@pytest.mark.parametrize("purpose, accepted", [("invitation", True), ("reset", True), ("mfa_reset", True), ("both", True), ("admin", False), ("", False)])
def test_the_link_purposes(purpose, accepted):
    """@story US-LGN01-007  @subtask ST-LGN01-007-BE-08"""
    connection, transaction = _open()
    try:
        user = str(uuid.uuid4())
        connection.execute(text("insert into admin_users (id, username, password_hash, role_code) values (:i, 'a@example.test', 'x', 'R')"), {"i": user})
        row = text("insert into invitation_links (id, user_id, purpose, token_hash, expires_at) values (:i, :u, :p, :h, '2026-12-14 00:00:00')")
        args = {"i": str(uuid.uuid4()), "u": user, "p": purpose, "h": "c" * 64}
        if accepted:
            connection.execute(row, args)
        else:
            with pytest.raises(IntegrityError):
                connection.execute(row, args)
    finally:
        transaction.rollback()
        connection.close()
