"""
@file     tests/postgres/test_tenant_purge_on_postgres.py
@module   Tenant lifecycle
@description
  Runs against PostgreSQL after migration 0035: the database function deletes every record of an offboarded tenant past its keep date (a row is made in each table first), keeps the tenant row, the audit trail and the deletion records, never touches another tenant, and refuses a tenant that is not due.
  In plain words: a purge cannot reach a live, suspended, early or already purged tenant, and no table that holds tenant records is forgotten.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-015
@subtask  ST-PLT01-015-BE-05
@owasp    A01 A04
"""
import asyncio
import datetime as dt
import importlib
import os
import re
import sys
import uuid

import pytest
from sqlalchemy import (
    JSON,
    Boolean,
    Date,
    DateTime,
    Float,
    Integer,
    MetaData,
    String,
    Text,
    Uuid,
    create_engine,
    text,
)
from sqlalchemy.exc import DBAPIError

from libs.database import PerCallRepositoryService, create_session_factory
from libs.tenants import TenantPurgeDatabaseRepository, TenantPurgeService

pytestmark = pytest.mark.skipif("FDAPI_PG_PLATFORM_URL" not in os.environ, reason="needs the PostgreSQL gate")
MIGRATION = importlib.import_module("migrations.versions.0035_tenant_purge")
REPORTS = importlib.import_module("migrations.versions.0036_report_jobs")  # widens the purge function with report_jobs and report_schedules (R120)
LIMITS = importlib.import_module("migrations.versions.0037_group_gate_limits")  # widens it again with group_gate_limits (R122)
KEPT = {"audit_log", "deletion_records"}
OFFBOARDED, EARLY, ACTIVE, SUSPENDED = (uuid.uuid4() for _ in range(4))
ALL = (OFFBOARDED, EARLY, ACTIVE, SUSPENDED)
SEED_ORDER = ("sites", "admin_users", "admin_sessions", "invitation_links", "mfa_factors", "password_history", "reset_requests", "employees", "face_templates", "upload_jobs", "upload_job_rows", "upload_job_photos",
              "evaluation_runs", "evaluation_results", "evaluation_points", "check_log", "usage_daily", "usage_monthly", "allowance_warnings", "devices", "api_keys", "parameter_requests", "parameter_values",
              "report_jobs", "report_schedules", "group_gate_limits", "tenant_policy", "tenant_limits", "tenant_features", "idempotency_keys", "audit_log", "deletion_records")


def run(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    return asyncio.run(coro)


def _url(name):
    return os.environ[f"FDAPI_PG_{name}_URL"].strip()


class Audit:
    def __init__(self):
        self.rows = []

    async def record(self, **kw):
        self.rows.append(kw)


CHOICE = re.compile(r"\(?(\w+)\)?(?:::\w+)? = ANY \(\(?ARRAY\[\(?'([^']+)'")


def _allowed(conn):
    """The first allowed word of each column that a CHECK limits to a list (so the made rows pass the table's own rules)."""
    found = {}
    for table, definition in conn.execute(text("SELECT conrelid::regclass::text, pg_get_constraintdef(oid) FROM pg_constraint WHERE contype = 'c'")):
        for column, word in CHOICE.findall(definition):
            found[(table, column)] = word
    return found


def _value(column, made):
    t = column.type
    if (column.table.name, column.name) in made["allowed"]:
        return made["allowed"][(column.table.name, column.name)]
    if column.foreign_keys:
        target = next(iter(column.foreign_keys)).column
        if target.table.name == "tenants":
            return made["tenant"]
        return made[target.table.name]
    if isinstance(t, Uuid):
        return uuid.uuid4()
    if column.type.__class__.__name__ == "Vector" or column.name == "embedding":
        return [1.0] + [0.0] * 511
    if isinstance(t, JSON) or column.type.__class__.__name__ in ("JSONB",):
        return {}
    if isinstance(t, Boolean):
        return False
    if isinstance(t, Integer):
        return 1
    if isinstance(t, Float) or column.type.__class__.__name__ in ("NUMERIC", "Numeric"):
        return 0.5
    if isinstance(t, DateTime):
        return dt.datetime.now(dt.UTC)
    if isinstance(t, Date):
        return dt.date.today()
    if isinstance(t, (String, Text)):
        return {"state": "queued", "status": "active", "result": "pending", "role_code": "20001", "kind": "password", "scope": "recognize", "step": "hour"}.get(column.name, "x" + uuid.uuid4().hex[:8])
    return None


def _seed(conn, meta, tenant):
    made: dict = {"tenant": tenant, "allowed": _allowed(conn)}
    for name in SEED_ORDER:
        table = meta.tables[name]
        values = {}
        for column in table.columns:
            if column.name == "tenant_id":
                values[column.name] = tenant
            elif column.primary_key and isinstance(column.type, Integer) and len(table.primary_key.columns) == 1:
                continue  # the database numbers it
            elif column.nullable and not column.primary_key and column.server_default is None:
                continue
            elif column.server_default is not None and not column.primary_key and not column.foreign_keys and column.name not in ("tenant_id",):
                continue
            else:
                values[column.name] = _value(column, made)
        for column in table.columns:
            if column.name in ("approver_id",) and column.name in values:
                values[column.name] = values.get("user_id")
        pk = list(table.primary_key.columns)
        got = conn.execute(table.insert().values(**values).returning(*pk)).first()
        if len(pk) == 1:
            made[name] = got[0]


def _wipe(c, meta):
    for t in ALL:
        for name in ("admin_sessions", "invitation_links", "mfa_factors", "password_history", "reset_requests"):
            c.execute(text(f"DELETE FROM {name} WHERE user_id IN (SELECT id FROM admin_users WHERE tenant_id = :t)"), {"t": str(t)})
        for name in reversed(SEED_ORDER):
            if name not in ("admin_sessions", "invitation_links", "mfa_factors", "password_history", "reset_requests") and "tenant_id" in meta.tables[name].columns:
                c.execute(text(f"DELETE FROM {name} WHERE tenant_id = :t"), {"t": str(t)})
    c.execute(text("DELETE FROM tenants WHERE id = ANY(:ids)"), {"ids": [str(t) for t in ALL]})


@pytest.fixture()
def world():
    owner = create_engine(_url("OWNER"))
    meta = MetaData()
    meta.reflect(owner)
    with owner.begin() as c:
        c.execute(text("ALTER TABLE audit_log DISABLE TRIGGER USER"))  # the owner may clean its own test rows
        _wipe(c, meta)
        rows = ((OFFBOARDED, "offboarded", "now() - interval '1 day'"), (EARLY, "offboarded", "now() + interval '30 days'"), (ACTIVE, "active", "NULL"), (SUSPENDED, "suspended", "NULL"))
        for t, status, until in rows:
            c.execute(text(f"INSERT INTO tenants (id, name, status, usage_retain_until, offboarded_at) VALUES (:t, 'x', '{status}', {until}, CASE WHEN '{status}' = 'offboarded' THEN now() - interval '13 months' END)"), {"t": str(t)})
    for t in ALL:
        with owner.begin() as c:
            _seed(c, meta, t)
    yield owner, meta
    with owner.begin() as c:
        _wipe(c, meta)
        c.execute(text("ALTER TABLE audit_log ENABLE TRIGGER USER"))


def _left(owner, meta, tenant):
    out = {}
    with owner.begin() as c:
        for name, table in meta.tables.items():
            if "tenant_id" in table.columns and name != "tenants":
                n = c.execute(text(f"SELECT count(*) FROM {name} WHERE tenant_id = :t"), {"t": str(tenant)}).scalar_one()
                if n:
                    out[name] = n
    return out


def _service(audit):
    return TenantPurgeService(PerCallRepositoryService(create_session_factory(_url("PLATFORM")), TenantPurgeDatabaseRepository), audit)


class TestTenantPurgeOnPostgres:
    def test_every_table_with_tenant_records_is_either_purged_or_kept_on_purpose(self, world):
        """@tc TC-PLT01-015-S70"""
        owner, meta = world
        with owner.begin() as c:
            tables = {r[0] for r in c.execute(text("SELECT table_name FROM information_schema.columns WHERE table_schema = 'public' AND column_name = 'tenant_id'"))}
        covered = set(MIGRATION.BY_TENANT) | set(REPORTS.NEW_TABLES) | set(LIMITS.NEW_TABLES) | {"admin_users", "sites"} | KEPT | {"tenants"}
        assert tables - covered == set(), f"classify these tables in the purge: {tables - covered}"

    def test_a_due_tenant_loses_every_record_and_keeps_its_row_the_audit_and_the_deletion_records(self, world):
        """@tc TC-PLT01-015-P70"""
        owner, meta = world
        before = _left(owner, meta, OFFBOARDED)
        assert {"employees", "face_templates", "api_keys", "check_log", "admin_users", "sites", "report_jobs", "report_schedules", "group_gate_limits"} <= set(before)
        audit = Audit()
        assert run(_service(audit).run()) == 1
        after = _left(owner, meta, OFFBOARDED)
        assert set(after) == KEPT & set(before), after
        with owner.begin() as c:
            assert c.execute(text("SELECT purged_at IS NOT NULL FROM tenants WHERE id = :t"), {"t": str(OFFBOARDED)}).scalar_one() is True
            sessions = c.execute(text("SELECT count(*) FROM admin_sessions s JOIN admin_users u ON u.id = s.user_id WHERE u.tenant_id = :t"), {"t": str(OFFBOARDED)}).scalar_one()
        assert sessions == 0 and audit.rows[0]["details"]["event"] == "tenant_data_purged" and audit.rows[0]["details"]["rows"] > 10

    def test_no_other_tenant_loses_a_row(self, world):
        """@tc TC-PLT01-015-S71"""
        owner, meta = world
        keep = {t: _left(owner, meta, t) for t in (EARLY, ACTIVE, SUSPENDED)}
        run(_service(Audit()).run())
        assert {t: _left(owner, meta, t) for t in (EARLY, ACTIVE, SUSPENDED)} == keep

    def test_the_function_refuses_a_tenant_that_is_not_due_even_when_asked_directly(self, world):
        """@tc TC-PLT01-015-S72"""
        owner, _ = world
        repo = PerCallRepositoryService(create_session_factory(_url("PLATFORM")), TenantPurgeDatabaseRepository)
        for tenant in (EARLY, ACTIVE, SUSPENDED, uuid.uuid4()):
            with pytest.raises((DBAPIError, Exception)):
                run(repo.purge(tenant))

    def test_a_second_pass_finds_nothing_and_a_purged_tenant_is_refused(self, world):
        """@tc TC-PLT01-015-P71"""
        run(_service(Audit()).run())
        assert run(_service(Audit()).run()) == 0
        repo = PerCallRepositoryService(create_session_factory(_url("PLATFORM")), TenantPurgeDatabaseRepository)
        with pytest.raises(Exception):  # noqa: B017
            run(repo.purge(OFFBOARDED))

    def test_the_app_role_cannot_run_the_function(self, world):
        """@tc TC-PLT01-015-S73"""
        engine = create_engine(_url("APP"))
        with pytest.raises(DBAPIError), engine.begin() as c:
            c.execute(text("SELECT purge_offboarded_tenant(:t)"), {"t": str(OFFBOARDED)})
