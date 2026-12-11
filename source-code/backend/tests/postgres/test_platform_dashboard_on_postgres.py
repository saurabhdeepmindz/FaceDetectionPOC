"""
@file     tests/postgres/test_platform_dashboard_on_postgres.py
@module   Platform dashboard
@description
  PostgreSQL tests of the platform dashboard read.
  In plain words: the platform role reads counts and times across tenants (or one), a test call is never counted, roaming and spoof refusals are told apart, and the answer holds no person.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-020, US-PLT03-021
@subtask  ST-PLT03-020-BE-10
@owasp   A01 A04 AC-SEC-PLT-02-01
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
from libs.telemetry import PlatformDashboardReadDatabaseRepository, PlatformWindow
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
            c.execute(text("DELETE FROM check_log WHERE tenant_id = :t"), {"t": str(tid)})
            c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": str(tid)})


async def _create(code):
    async with create_session_factory(_url("PLATFORM"))() as session:
        tenant = await TenantDatabaseRepository(session).insert(TenantModel(name="Pg Co " + code, short_code=code, delivery_type="cloud_hosted", region="ap-south-1", primary_contact="R"))
        await session.commit()
        CREATED.append(tenant.id)
        return tenant.id


async def _read(window):
    out = []

    async def act(session):
        repo = PlatformDashboardReadDatabaseRepository(session)
        out.append((await repo.figures(window), await repo.series(window, "hour"), await repo.reasons(window, 10), await repo.tenant_rows(window, 10), await repo.tenants()))

    await UnitOfWorkService(create_session_factory(_url("PLATFORM"))).run(TenantScope.platform_wide("u-1"), [act])
    return out[0]


class TestPlatformDashboardOnPostgres:
    def test_the_platform_reads_counts_across_tenants_and_one_tenant_and_never_a_test_call(self, owner):
        """@tc TC-PLT03-020-P01"""
        a, b = run(_create(f"PA{MARK}")), run(_create(f"PB{MARK}"))
        now = datetime.now(UTC)
        insert = text("INSERT INTO check_log (occurred_at, tenant_id, key_prefix, group_id, call, outcome, reason_code, request_id, timings_ms, gate_figures, photos_count, is_test) "
                      "VALUES (:at, :t, 'fdk_pg', 'g', :c, :o, :r, :rid, CAST(:tm AS json), CAST('{}' AS json), 1, :test)")
        rows = [
            (a, "verify", "matched", None, '{"total": 100}', False), (a, "verify", "matched", None, '{"total": 200}', False), (a, "identify", "not_matched", None, '{"total": 300}', False),
            (a, "verify", "refused", "ROAMING_TOO_FAR", '{"total": 50}', False), (a, "verify", "refused", "SPOOF_DETECTED_PASSIVE_PAD", '{"total": 60}', False),
            (a, "verify", "refused", "USER_NOT_ENROLLED", '{"total": 70}', False), (a, "verify", "matched", None, '{"total": 900}', True), (a, "enroll", "enrolled", None, '{"total": 900}', False),
            (b, "verify", "matched", None, '{"total": 120}', False),
        ]
        with owner.begin() as c:
            for n, (t, call, outcome, reason, tm, test) in enumerate(rows):
                c.execute(insert, {"at": now - timedelta(minutes=n), "t": str(t), "c": call, "o": outcome, "r": reason, "rid": f"pdash-{MARK}-{n}", "tm": tm, "test": test})
        both = PlatformWindow(now - timedelta(hours=1), now + timedelta(hours=1))
        f, series, reasons, trows, tenants = run(_read(both))
        assert f.matched >= 3 and f.not_matched >= 1 and f.roaming >= 1 and f.spoof >= 1 and f.refused >= 1 and f.tenants_with_checks >= 2 and f.p95_ms is not None
        assert sum(p.checks for p in series.points) >= 4 and {r for r, _ in reasons.reasons} >= {"ROAMING_TOO_FAR", "USER_NOT_ENROLLED"}
        ours = {r.code: r for r in trows if r.code in (f"PA{MARK}", f"PB{MARK}")}
        assert ours[f"PA{MARK}"].checks == 3 and (ours[f"PA{MARK}"].roaming, ours[f"PA{MARK}"].spoof, ours[f"PA{MARK}"].refused) == (1, 1, 1) and ours[f"PB{MARK}"].checks == 1
        assert {t.code for t in tenants} >= {f"PA{MARK}", f"PB{MARK}"}
        one = run(_read(PlatformWindow(both.start, both.end, a)))
        assert (one[0].matched, one[0].not_matched, one[0].roaming, one[0].spoof, one[0].refused, one[0].tenants_with_checks) == (2, 1, 1, 1, 1, 1)
