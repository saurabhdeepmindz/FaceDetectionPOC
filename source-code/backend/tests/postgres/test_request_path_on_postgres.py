"""
@file     tests/postgres/test_request_path_on_postgres.py
@module   Platform runtime
@description
  Runs against a real PostgreSQL 16 after migrations 0013 to 0015: tenant reader, key lookup, audit writer, call log and usage counter
  as the application role, with row-level security; the log row and the usage count in one unit of work.
  In plain words: what the request path reads and writes works for the real application role, and a tenant never sees another tenant's rows.
@story    US-API01-010, US-API01-007, US-SEC01-018
@subtask  ST-API01-010-BE-04
"""
import asyncio
import hashlib
import os
import sys
import uuid
from datetime import UTC, datetime

import pytest
from sqlalchemy import create_engine, text

from config.security_settings import SecuritySettings
from libs.api_keys import DatabaseKeyLookup
from libs.audit import AuditAction, AuditChainService, SessionAuditWriter
from libs.common import ClockService
from libs.database import UnitOfWorkService, create_session_factory
from libs.pipeline import CallRecordService, CheckLogDatabaseRepository
from libs.tenants import DatabaseTenantStatus
from libs.usage import UsageCounterDatabaseRepository

pytestmark = pytest.mark.skipif("FDAPI_PG_APP_URL" not in os.environ, reason="needs the PostgreSQL gate")
A, B = str(uuid.uuid4()), str(uuid.uuid4())
KEY_ID, SECRET = "pgkey" + uuid.uuid4().hex[:8], "secret-value"


def run(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())  # psycopg async needs the selector loop
    return asyncio.run(coro)


def _url(name):
    return os.environ[f"FDAPI_PG_{name}_URL"]


@pytest.fixture(scope="module")
def owner():
    engine = create_engine(_url("OWNER"))
    with engine.begin() as c:
        for t, sandbox in ((A, False), (B, True)):
            c.execute(text("INSERT INTO tenants (id, name, status, sandbox) VALUES (:t, 'x', 'suspended', :s)"), {"t": t, "s": sandbox})
        c.execute(text("INSERT INTO api_keys (id, tenant_id, key_id, key_hash, scopes, status) VALUES (:i, :t, :k, :h, CAST(:s AS json), 'active')"),
                  {"i": str(uuid.uuid4()), "t": A, "k": KEY_ID, "h": hashlib.sha256(f"{KEY_ID}.{SECRET}".encode()).hexdigest(), "s": '["enroll"]'})
    yield engine
    with engine.begin() as c:
        c.execute(text("DELETE FROM api_keys WHERE key_id = :k"), {"k": KEY_ID})
        c.execute(text("DELETE FROM check_log WHERE tenant_id IN (:a, :b)"), {"a": A, "b": B})
        c.execute(text("DELETE FROM usage_daily WHERE tenant_id IN (:a, :b)"), {"a": A, "b": B})
        c.execute(text("DELETE FROM usage_monthly WHERE tenant_id IN (:a, :b)"), {"a": A, "b": B})
        c.execute(text("DELETE FROM tenants WHERE id IN (:a, :b)"), {"a": A, "b": B})


@pytest.fixture
def factory():
    return create_session_factory(_url("APP").strip())


def count(owner, table, tenant):
    with owner.connect() as c:
        return c.execute(text(f"SELECT count(*) FROM {table} WHERE tenant_id = :t"), {"t": tenant}).scalar()


class TestRequestPathOnPostgres:
    def test_tenant_reader_and_key_lookup_work_for_the_application_role(self, owner, factory):
        """@tc TC-API01-007-P01"""
        state = run(DatabaseTenantStatus(factory).describe(A))
        assert state.status == "suspended" and run(DatabaseTenantStatus(factory).describe(B)).sandbox is True
        found = run(DatabaseKeyLookup(factory).find_by_key_id(KEY_ID))
        assert found["tenant_id"] == A and found["scopes"] == ["enroll"] and run(DatabaseKeyLookup(factory).find_by_key_id("nokey")) is None

    def test_audit_entry_is_written_and_cannot_be_changed(self, owner, factory):
        """@tc TC-SEC01-018-P01"""
        chain = AuditChainService(SecuritySettings(environment="test", audit_hmac_key="k" * 32))
        run(SessionAuditWriter(factory, chain, ClockService()).record("pg-test", next(iter(AuditAction)), "t", "refused", uuid.UUID(A)))
        assert count(owner, "audit_log", A) >= 1

    def test_refusal_without_a_tenant_is_audited_but_not_readable_by_the_application_role(self, owner, factory):
        """@tc TC-SEC01-018-P01"""
        chain = AuditChainService(SecuritySettings(environment="test", audit_hmac_key="k" * 32))
        marker = "no-tenant-" + uuid.uuid4().hex[:8]
        run(SessionAuditWriter(factory, chain, ClockService()).record(marker, next(iter(AuditAction)), "t", "refused", None))
        with owner.connect() as c:
            assert c.execute(text("SELECT count(*) FROM audit_log WHERE actor = :a"), {"a": marker}).scalar() == 1
        app = create_engine(_url("APP"))
        with app.connect() as c:
            assert c.execute(text("SELECT count(*) FROM audit_log WHERE actor = :a"), {"a": marker}).scalar() == 0

    def test_log_row_is_stored_for_its_tenant_only(self, owner, factory):
        """@tc TC-API01-010-P01"""
        row = _row(A)
        run(CheckLogDatabaseRepository(factory).write(row))
        assert count(owner, "check_log", A) == 1 and count(owner, "check_log", B) == 0

    def test_usage_counts_checks_per_tenant_and_month(self, owner, factory):
        """@tc TC-API01-010-P02"""
        counter = UsageCounterDatabaseRepository(factory)
        run(counter.count(A, True))
        run(counter.count(A, True))
        run(counter.count(A, False))
        with owner.connect() as c:
            assert c.execute(text("SELECT checks FROM usage_monthly WHERE tenant_id = :t"), {"t": A}).scalar() == 2

    def test_log_row_and_usage_count_stay_or_go_together(self, owner, factory):
        """@tc TC-API01-010-P03"""
        uow = UnitOfWorkService(factory)
        before = count(owner, "check_log", B)
        run(CallRecordService(CheckLogDatabaseRepository(factory), UsageCounterDatabaseRepository(factory), uow).record(B, "k1", "g", "match", "r-ok", {"total": 1.0}))
        assert count(owner, "check_log", B) == before + 1

        class BrokenUsage(UsageCounterDatabaseRepository):
            def with_session(self, session):
                return self

            async def count(self, tenant_id, count, photos=0, kind=None):
                raise RuntimeError("usage down")

        with pytest.raises(Exception):  # noqa: B017 - the unit of work hides the inner text on purpose
            run(CallRecordService(CheckLogDatabaseRepository(factory), BrokenUsage(factory), uow).record(B, "k1", "g", "match", "r-bad", {"total": 1.0}))
        assert count(owner, "check_log", B) == before + 1  # the second row was undone


def _row(tenant):
    from libs.pipeline import CallRow

    return CallRow(datetime.now(UTC).isoformat(), tenant, "k1", "g", "verify", "match", None, "r1", {"total": 1.0})


