"""
@file     tests/postgres/test_policy_changes_on_postgres.py
@module   Audit Log Viewer
@description
  PostgreSQL test of the policy-change read.
  In plain words: a tenant reads its own policy-change rows with the name of the person, newest first and not older than the start; another tenant sees none of them; rows of other events are left out.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-004
@subtask  ST-TEN06-004-BE-06
@owasp   A01 A09
"""
import asyncio
import os
import sys
import uuid
from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import create_engine, text

from libs.audit import PolicyChangeReadDatabaseRepository
from libs.common import TenantScope
from libs.database import UnitOfWorkService, create_session_factory
from libs.tenants import TenantDatabaseRepository, TenantModel

pytestmark = pytest.mark.skipif("FDAPI_PG_APP_URL" not in os.environ, reason="needs the PostgreSQL gate")
MARK = uuid.uuid4().hex[:8]
CREATED = []


def run(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())  # psycopg async needs the selector loop
    return asyncio.run(coro)


def _url(name):
    return os.environ[f"FDAPI_PG_{name}_URL"].strip()


@pytest.fixture(scope="module")
def owner():
    engine = create_engine(_url("OWNER"))
    yield engine
    with engine.begin() as c:
        for tid in CREATED:
            for table in ("audit_log", "admin_users"):
                c.execute(text(f"DELETE FROM {table} WHERE tenant_id = :t"), {"t": str(tid)})
            c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": str(tid)})


async def _create(code):
    async with create_session_factory(_url("PLATFORM"))() as session:
        tenant = await TenantDatabaseRepository(session).insert(TenantModel(name="Pg Co " + code, short_code=code, delivery_type="cloud_hosted", region="ap-south-1", primary_contact="R"))
        await session.commit()
        CREATED.append(tenant.id)
        return tenant.id


async def _read(tenant, start):
    out = []

    async def act(session):
        out.extend(await PolicyChangeReadDatabaseRepository(session).since(start, 50))

    await UnitOfWorkService(create_session_factory(_url("APP"))).run(TenantScope.for_tenant(str(tenant), "u-1"), [act])
    return out


class TestPolicyChangesOnPostgres:
    def test_a_tenant_reads_its_own_policy_changes_with_the_name_and_no_other_tenants(self, owner):
        """@tc TC-TEN06-004-P02"""
        a, b = run(_create(f"PA{MARK}")), run(_create(f"PB{MARK}"))
        now = datetime.now(UTC)
        person = uuid.uuid4()
        insert = text("INSERT INTO audit_log (tenant_id, actor, action, target, result, details, created_at, row_mac) VALUES (:t, :a, 'admin_action', 'policy', 'success', CAST(:d AS json), :c, 'm')")
        with owner.begin() as c:
            c.execute(text("INSERT INTO admin_users (id, tenant_id, username, password_hash, role_code, status, failed_count) VALUES (:i, :t, :u, 'x', '20001', 'active', 0)"), {"i": person, "t": str(a), "u": f"pg-{MARK}@example.com"})
            for n, (who, event, field, old, new, age) in enumerate([
                (person, "policy_changed", "match_threshold", 0.6, 0.7, 1), (person, "policy_changed", "min_face_size", 80, 90, 2),
                (uuid.uuid4(), "policy_changed", "match_threshold", 0.5, 0.6, 3), (person, "dashboard_exported", None, None, None, 1), (person, "policy_changed", "old_one", 1, 2, 400)]):
                d = '{"event": "%s", "field": %s, "old": %s, "new": %s}' % (event, "null" if field is None else '"%s"' % field, "null" if old is None else old, "null" if new is None else new)
                c.execute(insert, {"t": str(a), "a": str(who), "d": d, "c": now - timedelta(days=age)})
            c.execute(insert, {"t": str(b), "a": str(person), "d": '{"event": "policy_changed", "field": "other", "old": 1, "new": 2}', "c": now})
        rows = run(_read(a, now - timedelta(days=365)))
        assert [(r.field, r.old, r.new, r.by) for r in rows] == [("match_threshold", "0.6", "0.7", f"pg-{MARK}@example.com"), ("min_face_size", "80", "90", f"pg-{MARK}@example.com"), ("match_threshold", "0.5", "0.6", None)]
        assert [r.field for r in run(_read(b, now - timedelta(days=365)))] == ["other"]
        assert run(_read(a, now + timedelta(days=1))) == []
