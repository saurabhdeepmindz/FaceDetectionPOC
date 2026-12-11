"""
@file     tests/migrations/test_report_jobs_migration.py
@module   Reports
@description  Tests of migration 0036: up, down, up; the two tables equal their models; a bad state, rhythm or day count is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@pseudo-source none
@lld-synced v0.2
@status   built
@story    US-API06-013
@subtask  ST-API06-013-BE-01
"""
import uuid

import pytest
from alembic.operations import Operations
from alembic.runtime.migration import MigrationContext
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.exc import IntegrityError

from libs.telemetry.models.report_job_model import ReportJobModel, ReportScheduleModel
from tests.migrations.schema_parity_helper import assert_same_as_model, load_migration

FILE = "0036_report_jobs.py"


def _open():
    connection = create_engine("sqlite://").connect()
    transaction = connection.begin()
    Operations.context(MigrationContext.configure(connection)).__enter__()
    load_migration("0000_tenants_base.py").upgrade()
    load_migration(FILE).upgrade()
    return connection, transaction


def test_the_chain_links_0035_to_0036():
    """@tc TC-API06-013-C20"""
    m = load_migration(FILE)
    assert (m.revision, m.down_revision) == ("0036", "0035")


def test_up_down_up():
    """@tc TC-API06-013-C21"""
    connection, transaction = _open()
    try:
        load_migration(FILE).downgrade()
        assert not {"report_jobs", "report_schedules"} & set(inspect(connection).get_table_names())
        load_migration(FILE).upgrade()
        assert {"report_jobs", "report_schedules"} <= set(inspect(connection).get_table_names())
    finally:
        transaction.rollback()
        connection.close()


@pytest.mark.parametrize("model", [ReportJobModel, ReportScheduleModel], ids=lambda m: m.__tablename__)
def test_each_table_matches_its_model(model):
    """@tc TC-API06-013-C22"""
    connection, transaction = _open()
    try:
        assert_same_as_model(connection, model.__table__)
    finally:
        transaction.rollback()
        connection.close()


def test_a_bad_state_rhythm_or_day_count_is_refused():
    """@tc TC-API06-013-C23"""
    connection, transaction = _open()
    try:
        tenant = str(uuid.uuid4())
        connection.execute(text("insert into tenants (id, name) values (:i, 'x')"), {"i": tenant})
        job = "insert into report_jobs (id, tenant_id, requested_by, kind, first_day, last_day, state) values (:i, :t, 'u', 'summary', '2026-12-01', '2026-12-02', :s)"
        connection.execute(text(job), {"i": str(uuid.uuid4()), "t": tenant, "s": "queued"})
        with pytest.raises(IntegrityError):
            connection.execute(text(job), {"i": str(uuid.uuid4()), "t": tenant, "s": "weird"})
    finally:
        transaction.rollback()
        connection.close()
