"""
@file     tests/postgres/test_dashboard_on_postgres.py
@module   Tenant dashboard
@description
  PostgreSQL tests of the dashboard read.
  In plain words: counts, refusal reasons, response times, the hourly series and the gates come from real rows of the tenant only; a test call is never counted; another tenant sees none of it.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-003, US-TEN01-004
@subtask  ST-TEN01-003-BE-16
@owasp   A01 A04 AC-SEC-TEN-03-01
"""
import asyncio
import os
import sys
import uuid
from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import create_engine, text

from libs.common import TenantScope
from libs.database import UnitOfWorkService, create_session_factory
from libs.telemetry import DashboardReadDatabaseRepository, Extras, Window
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
            for table in ("check_log", "sites"):
                c.execute(text(f"DELETE FROM {table} WHERE tenant_id = :t"), {"t": str(tid)})
            c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": str(tid)})


async def _create(code):
    async with create_session_factory(_url("PLATFORM"))() as session:
        tenant = await TenantDatabaseRepository(session).insert(TenantModel(name="Pg Co " + code, short_code=code, delivery_type="cloud_hosted", region="ap-south-1", primary_contact="R"))
        await session.commit()
        CREATED.append(tenant.id)
        return tenant.id


async def _read(tenant, window, step="hour"):
    out = []

    async def act(session):
        repo = DashboardReadDatabaseRepository(session)
        out.append((await repo.figures(window), await repo.reasons(window, 10), await repo.series(window, step), await repo.gates(), await repo.has_data(), await repo.extras(window)))

    await UnitOfWorkService(create_session_factory(_url("APP"))).run(TenantScope.for_tenant(str(tenant), "u-1"), [act])
    return out[0]


class TestDashboardOnPostgres:
    def test_a_tenant_reads_its_own_counts_reasons_series_and_gates_and_never_a_test_call(self, owner):
        """@tc TC-TEN01-003-P09"""
        a, b = run(_create(f"DA{MARK}")), run(_create(f"DB{MARK}"))
        now = datetime.now(UTC)
        insert = text("INSERT INTO check_log (occurred_at, tenant_id, key_prefix, group_id, call, outcome, reason_code, request_id, timings_ms, gate_figures, photos_count, is_test) "
                      "VALUES (:at, :t, 'fdk_pg', :g, :c, :o, :r, :rid, CAST(:tm AS json), CAST('{}' AS json), 1, :test)")
        rows = [
            ("verify", "matched", None, "grp_one", '{"total": 100}', False), ("verify", "matched", None, "grp_one", '{"total": 200}', False), ("identify", "not_matched", None, "grp_two", '{"total": 300}', False),
            ("verify", "refused", "FACE_TOO_SMALL", "grp_one", '{"total": 50}', False), ("verify", "refused", "SPOOF_SUSPECTED", "grp_one", '{"total": 60}', False),
            ("enroll", "enrolled", None, "grp_one", '{"total": 900}', False), ("verify", "matched", None, "grp_one", '{"total": 900}', True),
            ("verify", "error", "INTERNAL_ERROR", "grp_one", '{}', False),
        ]
        with owner.begin() as c:
            for n, (call, outcome, reason, group, tm, test) in enumerate(rows):
                c.execute(insert, {"at": now - timedelta(minutes=n), "t": str(a), "g": group, "c": call, "o": outcome, "r": reason, "rid": f"dash-{MARK}-{n}", "tm": tm, "test": test})
            c.execute(text("INSERT INTO sites (id, tenant_id, site_id, name, name_key, state) VALUES (:i, :t, 'grp_one', 'Main gate', 'main gate', 'active'), (:j, :t, 'grp_old', 'Old gate', 'old gate', 'deactivated')"), {"i": uuid.uuid4(), "j": uuid.uuid4(), "t": str(a)})
        window = Window(now - timedelta(hours=1), now + timedelta(hours=1))
        f, reasons, series, gates, has, extras = run(_read(a, window))
        assert (f.matched, f.not_matched, f.refused, f.spoof) == (2, 1, 1, 1)
        assert f.p95_ms is not None and 270 <= f.p95_ms <= 300 and f.avg_ms == 142.0
        assert [(r.reason, r.count) for r in reasons] == [("FACE_TOO_SMALL", 1), ("SPOOF_SUSPECTED", 1)]
        assert sum(p.checks for p in series.points) == 3 and series.step == "hour"
        assert [(g.gate_id, g.name) for g in gates] == [("grp_one", "Main gate")] and has is True
        assert [(r.reason, r.count) for r in extras.spoof_reasons] == [("SPOOF_SUSPECTED", 1)] and extras.server_errors == 1
        assert extras.busiest_at is not None and extras.busiest_checks >= 1 and extras.busiest_at.tzinfo is None
        assert run(_read(b, window))[5] == Extras()
        only_two = run(_read(a, Window(window.start, window.end, "grp_two")))[0]
        assert (only_two.matched, only_two.not_matched) == (0, 1)
        other = run(_read(b, window))
        assert other[0].matched == 0 and other[1] == [] and other[3] == [] and other[4] is False
        assert len(run(_read(a, window, "day"))[2].points) >= 1
