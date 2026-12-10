"""
@file     tests/postgres/test_usage_on_postgres.py
@module   Tenant usage
@description
  PostgreSQL tests of the day counter and the usage read.
  In plain words: a counted check writes the month and the day in one go, an uncounted call writes nothing, a tenant reads only its own days, and the device role cannot delete a day.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-07
@owasp   A01 A04 AC-SEC-TEN-15-01
"""
import asyncio
import os
import sys
import uuid
from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import DBAPIError

from libs.audit import CheckLogFilter, CheckLogReadDatabaseRepository
from libs.common import Principal, RoleCode, TenantScope
from libs.database import UnitOfWorkService, create_session_factory
from libs.tenants import (
    TenantDatabaseRepository,
    TenantLimitsDatabaseRepository,
    TenantLimitsModel,
    TenantModel,
)
from libs.usage import (
    IstDayService,
    PlatformOverviewService,
    PlatformUsageReadDatabaseRepository,
    PlatformUsageService,
    UsageCounterDatabaseRepository,
    UsageReadDatabaseRepository,
)

pytestmark = pytest.mark.skipif("FDAPI_PG_APP_URL" not in os.environ, reason="needs the PostgreSQL gate")
MARK = uuid.uuid4().hex[:8]
CREATED = []
TODAY = IstDayService.day_of(datetime.now(UTC))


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
            for table in ("check_log", "usage_daily", "usage_monthly", "tenant_limits"):
                c.execute(text(f"DELETE FROM {table} WHERE tenant_id = :t"), {"t": str(tid)})
            c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": str(tid)})


async def _create(code, allowance=1000):
    async with create_session_factory(_url("PLATFORM"))() as session:
        tenant = await TenantDatabaseRepository(session).insert(TenantModel(name="Pg Co " + code, short_code=code, delivery_type="cloud_hosted", region="ap-south-1", primary_contact="R"))
        await TenantLimitsDatabaseRepository(session).create(TenantLimitsModel(tenant_id=tenant.id, requests_per_minute=60, monthly_allowance=allowance))
        await session.commit()
        CREATED.append(tenant.id)
        return tenant.id


async def _read(tenant):
    out = []

    async def act(session):
        repo = UsageReadDatabaseRepository(session)
        out.append((await repo.allowance(tenant), await repo.month_totals(tenant, TODAY.replace(day=1)), await repo.days(tenant, TODAY.replace(day=1), TODAY)))

    await UnitOfWorkService(create_session_factory(_url("APP"))).run(TenantScope.for_tenant(str(tenant), "u-1"), [act])
    return out[0]


class TestUsageOnPostgres:
    def test_a_counted_check_writes_the_month_and_the_day_and_an_uncounted_call_writes_nothing(self, owner):
        """@tc TC-TEN08-001-P08"""
        t = run(_create(f"UA{MARK}", 777))
        counter = UsageCounterDatabaseRepository(create_session_factory(_url("APP")))
        run(counter.count(str(t), True, 2))
        run(counter.count(str(t), True, 3))
        run(counter.count(str(t), False, 5))
        allowance, month, days = run(_read(t))
        assert allowance == 777 and month == (2, 5) and days == {TODAY: (2, 5)}

    def test_a_tenant_reads_only_its_own_days(self, owner):
        """@tc TC-TEN08-001-S05"""
        a, b = run(_create(f"UB{MARK}")), run(_create(f"UC{MARK}"))
        run(UsageCounterDatabaseRepository(create_session_factory(_url("APP"))).count(str(a), True, 1))
        assert run(_read(b))[1:] == (None, {})
        assert run(_read(a))[2] == {TODAY: (1, 1)}

    def test_the_device_role_can_neither_delete_a_day_nor_see_another_tenants_row(self, owner):
        """@tc TC-TEN08-001-S06"""
        mine, other = run(_create(f"UD{MARK}")), run(_create(f"UE{MARK}"))
        counter = UsageCounterDatabaseRepository(create_session_factory(_url("APP")))
        run(counter.count(str(mine), True, 1))
        run(counter.count(str(other), True, 1))
        app = create_engine(_url("APP"))
        with app.begin() as c:
            c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": str(mine)})
            assert {str(r[0]) for r in c.execute(text("SELECT tenant_id FROM usage_daily"))} == {str(mine)}
        with pytest.raises(DBAPIError), app.begin() as c:
            c.execute(text("DELETE FROM usage_daily"))


class TestPlatformUsageOnPostgres:
    def test_the_platform_reads_every_tenants_outcomes_and_a_refused_call_adds_no_check(self, owner):
        """@tc TC-PLT03-003-P03"""
        a, b = run(_create(f"PA{MARK}")), run(_create(f"PB{MARK}"))
        counter = UsageCounterDatabaseRepository(create_session_factory(_url("APP")))
        for tenant, kind, count in ((a, "matched", True), (a, "matched", True), (a, "not_matched", True), (a, "refused", False), (a, "spoof", False), (b, "not_matched", True)):
            run(counter.count(str(tenant), count, 1 if count else 0, kind))
        service = PlatformUsageService(UnitOfWorkService(create_session_factory(_url("PLATFORM"))), PlatformUsageReadDatabaseRepository, _no_audit)
        report = run(service.report(Principal(kind="user", subject_id="p-1", tenant_id=None, role=RoleCode.PLATFORM_SUPPORT)))
        rows = {r["code"]: r for r in report["rows"]}
        assert (rows[f"PA{MARK}"]["checks"], rows[f"PA{MARK}"]["matched"], rows[f"PA{MARK}"]["not_matched"], rows[f"PA{MARK}"]["refused"], rows[f"PA{MARK}"]["spoof"], rows[f"PA{MARK}"]["photos"]) == (3, 2, 1, 1, 1, 3)
        assert (rows[f"PB{MARK}"]["checks"], rows[f"PB{MARK}"]["not_matched"]) == (1, 1)  # other rows of this test run may have checks without an outcome, so the whole-report flag is not asserted here
        one = run(service.report(Principal(kind="user", subject_id="p-1", tenant_id=None, role=RoleCode.PLATFORM_SUPPORT), None, None, str(b)))
        assert [r["code"] for r in one["rows"]] == [f"PB{MARK}"]

    def test_the_device_role_sees_only_its_own_month_row_and_cannot_delete_it(self, owner):
        """@tc TC-PLT03-003-S02"""
        mine, other = run(_create(f"PC{MARK}")), run(_create(f"PD{MARK}"))
        counter = UsageCounterDatabaseRepository(create_session_factory(_url("APP")))
        run(counter.count(str(mine), True, 1, "matched"))
        run(counter.count(str(other), True, 1, "matched"))
        app = create_engine(_url("APP"))
        with app.begin() as c:
            c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": str(mine)})
            assert {str(r[0]) for r in c.execute(text("SELECT tenant_id FROM usage_monthly"))} == {str(mine)}
        with pytest.raises(DBAPIError), app.begin() as c:
            c.execute(text("DELETE FROM usage_monthly"))

    def test_the_overview_counts_by_state_lists_the_busiest_and_those_near_their_allowance(self, owner):
        """@tc TC-PLT03-005-P04"""
        a, b = run(_create(f"OA{MARK}", 4)), run(_create(f"OB{MARK}", 1000))
        counter = UsageCounterDatabaseRepository(create_session_factory(_url("APP")))
        for _ in range(4):
            run(counter.count(str(a), True, 1, "matched"))
        run(counter.count(str(b), True, 1, "not_matched"))
        service = PlatformOverviewService(UnitOfWorkService(create_session_factory(_url("PLATFORM"))), PlatformUsageReadDatabaseRepository)
        view = run(service.build(Principal(kind="user", subject_id="p-1", tenant_id=None, role=RoleCode.PLATFORM_SUPPORT)))
        names = {n["code"]: n for n in view["near_allowance"]}
        assert names[f"OA{MARK}"]["percent"] == 100 and f"OB{MARK}" not in names
        assert {x["code"] for x in view["busiest"]} >= {f"OA{MARK}"} and view["counts"]["active"] >= 2
        assert view["checks_this_month"] >= 5 and not view["empty"]


    def test_the_audit_log_shows_a_tenant_only_its_own_checks_newest_first_and_never_a_test_call(self, owner):
        """@tc TC-TEN07-002-P09"""
        a, b = run(_create(f"LA{MARK}")), run(_create(f"LB{MARK}"))
        insert = text("INSERT INTO check_log (occurred_at, tenant_id, key_prefix, group_id, call, outcome, reason_code, request_id, timings_ms, gate_figures, photos_count, is_test) "
                      "VALUES (:at, :t, 'fdk_pg', :g, 'verify', :o, NULL, :r, CAST(:tm AS json), CAST('{}' AS json), 1, :test)")
        now = datetime.now(UTC)
        with owner.begin() as c:
            for n, (tenant, outcome, test) in enumerate([(a, "matched", False), (a, "not_matched", False), (a, "matched", True), (b, "matched", False)]):
                c.execute(insert, {"at": now - timedelta(minutes=n), "t": str(tenant), "g": "g1", "o": outcome, "r": f"pg-{MARK}-{n}", "tm": '{"total": 12.5, "detect": 4.0}', "test": test})

        async def page(tenant, flt, after=None, limit=10):
            out = []

            async def act(session):
                out.append(await CheckLogReadDatabaseRepository(session).page(flt, after, limit))

            await UnitOfWorkService(create_session_factory(_url("APP"))).run(TenantScope.for_tenant(str(tenant), "u-1"), [act])
            return out[0]

        window = CheckLogFilter(now - timedelta(hours=1), now + timedelta(hours=1))
        mine = run(page(a, window))
        assert [e.request_id for e in mine] == [f"pg-{MARK}-0", f"pg-{MARK}-1"] and mine[0].timings_ms["total"] == 12.5
        assert [e.request_id for e in run(page(b, window))] == [f"pg-{MARK}-3"]
        assert [e.request_id for e in run(page(a, CheckLogFilter(window.start, window.end, outcome="not_matched")))] == [f"pg-{MARK}-1"]
        assert [e.request_id for e in run(page(a, window, (mine[0].occurred_at, mine[0].entry_id)))] == [f"pg-{MARK}-1"]


async def _no_audit(actor, event, details):
    return None
