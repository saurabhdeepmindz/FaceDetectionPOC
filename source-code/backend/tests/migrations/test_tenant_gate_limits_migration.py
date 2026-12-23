"""
@file     tests/migrations/test_tenant_gate_limits_migration.py
@module   Match policy
@description
  Tests of migration 0039: five nullable gate-limit columns on tenant_policy.
  In plain words: the chain links 0038 to 0039; up, down and up again works; old rows stay valid (NULL means the standard).
@author   Project team
@version  0.1.0
@status   built
@story    US-TEN06-014
@subtask  ST-TEN06-014-BE-02
"""
import uuid

from alembic.operations import Operations
from alembic.runtime.migration import MigrationContext
from sqlalchemy import create_engine, inspect, text

from tests.migrations.schema_parity_helper import load_migration

FILE = "0039_tenant_gate_limits.py"
COLUMNS = {"min_face_height_percent", "max_centre_offset_percent", "max_yaw_deg", "max_pitch_deg", "max_roll_deg"}


def _open():
    connection = create_engine("sqlite://").connect()
    transaction = connection.begin()
    Operations.context(MigrationContext.configure(connection)).__enter__()
    load_migration("0000_tenants_base.py").upgrade()
    load_migration("0025_tenant_policy.py").upgrade()
    return connection, transaction


def test_the_chain_links_0038_to_0039():
    """@tc TC-TEN06-014-C01"""
    m = load_migration(FILE)
    assert (m.revision, m.down_revision) == ("0039", "0038")


def test_up_down_up_adds_and_removes_the_five_columns():
    """@tc TC-TEN06-014-C02"""
    connection, transaction = _open()
    try:
        names = lambda: {c["name"] for c in inspect(connection).get_columns("tenant_policy")}
        assert not COLUMNS & names()
        load_migration(FILE).upgrade()
        assert COLUMNS <= names()
        load_migration(FILE).downgrade()
        assert not COLUMNS & names()
        load_migration(FILE).upgrade()
        assert COLUMNS <= names()
    finally:
        transaction.rollback()
        connection.close()


def test_the_columns_are_nullable_and_an_old_row_stays_valid():
    """@tc TC-TEN06-014-C03"""
    connection, transaction = _open()
    try:
        tenant = str(uuid.uuid4())
        connection.execute(text("INSERT INTO tenants (id, name) VALUES (:i, 'T')"), {"i": tenant})
        connection.execute(text("INSERT INTO tenant_policy (tenant_id, match_threshold, min_face_px, max_head_angle_deg, liveness_threshold, updated_by) VALUES (:i, 0.42, 80, 25, 0.58, 'x')"), {"i": tenant})
        load_migration(FILE).upgrade()
        row = connection.execute(text("SELECT min_face_height_percent, max_pitch_deg FROM tenant_policy")).first()
        assert tuple(row) == (None, None)
        assert all(c["nullable"] for c in inspect(connection).get_columns("tenant_policy") if c["name"] in COLUMNS)
    finally:
        transaction.rollback()
        connection.close()
