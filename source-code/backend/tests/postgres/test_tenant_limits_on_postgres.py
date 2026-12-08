"""
@file     tests/postgres/test_tenant_limits_on_postgres.py
@module   Tenant limits
@description
  PostgreSQL tests of the capability switches, the limit reader of the device API and the 80 per cent warning.
  In plain words: the device API role reads only its own tenant's limits and switches and cannot write them; a saved change is read on the next call; the warning flag is written once a month and a suspended tenant is not warned.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-004, US-PLT02-005, US-PLT02-007, US-PLT02-008
@subtask  ST-PLT02-007-BE-07
@owasp   A01 A04 AC-SEC-PLT-06-05
"""
import asyncio
import os
import sys
import uuid
from datetime import UTC, datetime

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import DBAPIError

from libs.common import ClockService
from libs.database import UnitOfWorkService, create_session_factory
from libs.tenants import (
    AllowanceDatabaseRepository,
    AllowanceWarningService,
    DatabaseTenantLimits,
    EffectiveLimitService,
    TenantDatabaseRepository,
    TenantFeaturesDatabaseRepository,
    TenantLimitsDatabaseRepository,
    TenantLimitsModel,
    TenantModel,
)

pytestmark = pytest.mark.skipif("FDAPI_PG_APP_URL" not in os.environ, reason="needs the PostgreSQL gate")
MARK = uuid.uuid4().hex[:8]
CREATED = []
MONTH = datetime.now(UTC).date().replace(day=1)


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
            for table in ("allowance_warnings", "tenant_features", "usage_monthly", "tenant_limits"):
                c.execute(text(f"DELETE FROM {table} WHERE tenant_id = :t"), {"t": str(tid)})
            c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": str(tid)})


@pytest.fixture
def platform():
    return create_session_factory(_url("PLATFORM"))


@pytest.fixture
def app_factory():
    return create_session_factory(_url("APP"))


async def _create(factory, code, rpm=60, allowance=1000):
    async with factory() as session:
        tenant = await TenantDatabaseRepository(session).insert(TenantModel(name="Pg Co " + code, short_code=code, delivery_type="cloud_hosted", region="ap-south-1", primary_contact="R"))
        await TenantLimitsDatabaseRepository(session).create(TenantLimitsModel(tenant_id=tenant.id, requests_per_minute=rpm, monthly_allowance=allowance))
        await session.commit()
        CREATED.append(tenant.id)
        return tenant.id


async def _switch(factory, tenant_id, switches):
    async with factory() as session:
        await TenantFeaturesDatabaseRepository(session).set_many(tenant_id, switches)
        await session.commit()


def _usage(owner, tenant_id, checks):
    with owner.begin() as c:
        c.execute(text("INSERT INTO usage_monthly (tenant_id, month, checks) VALUES (:t, :m, :n) ON CONFLICT (tenant_id, month) DO UPDATE SET checks = :n"), {"t": str(tenant_id), "m": MONTH, "n": checks})


class TestLimitsOnPostgres:
    def test_the_device_role_reads_its_own_limits_switches_and_usage_and_a_saved_change_shows_next_call(self, owner, platform, app_factory):
        """@tc TC-PLT02-004-P01"""
        mine, other = run(_create(platform, f"LA{MARK}", 25, 500)), run(_create(platform, f"LB{MARK}", 99, 900))
        run(_switch(platform, mine, {"infrared": True}))
        run(_switch(platform, other, {"standalone_liveness": True}))
        _usage(owner, mine, 123)
        reader = DatabaseTenantLimits(app_factory)
        got = run(reader.describe(str(mine)))
        assert (got.requests_per_minute, got.monthly_allowance, set(got.features)) == (25, 500, {"infrared"})
        assert run(reader.used_this_month(str(mine))) == 123 and run(reader.used_this_month(str(other))) == 0
        run(_switch(platform, mine, {"infrared": False, "standalone_liveness": True}))
        assert set(run(reader.describe(str(mine))).features) == {"standalone_liveness"}
        assert run(reader.describe(str(uuid.uuid4()))) is None and run(reader.describe("not-an-id")) is None
        assert run(EffectiveLimitService(reader).requests_per_minute(str(other))) == 99

    def test_the_switch_is_an_upsert_and_a_missing_row_is_off(self, owner, platform):
        """@tc TC-PLT02-003-P01"""
        t = run(_create(platform, f"LC{MARK}"))

        async def read():
            async with platform() as session:
                return await TenantFeaturesDatabaseRepository(session).switches(t)

        assert run(read()) == {"infrared": False, "standalone_liveness": False}
        run(_switch(platform, t, {"infrared": True}))
        run(_switch(platform, t, {"infrared": True}))
        run(_switch(platform, t, {"infrared": False}))
        assert run(read()) == {"infrared": False, "standalone_liveness": False}
        with owner.connect() as c:
            assert c.execute(text("SELECT count(*) FROM tenant_features WHERE tenant_id = :t"), {"t": str(t)}).scalar() == 1

    def test_the_device_role_cannot_write_the_switches_or_the_warning_flags_and_sees_only_its_own_rows(self, owner, platform):
        """@tc TC-PLT02-007-S01"""
        mine, other = run(_create(platform, f"LD{MARK}")), run(_create(platform, f"LE{MARK}"))
        run(_switch(platform, mine, {"infrared": True}))
        run(_switch(platform, other, {"infrared": True}))
        app = create_engine(_url("APP"))
        with app.begin() as c:
            c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": str(mine)})
            assert {str(r[0]) for r in c.execute(text("SELECT tenant_id FROM tenant_features"))} == {str(mine)}
        for sql in ("INSERT INTO tenant_features (tenant_id, feature, enabled) VALUES (:t, 'infrared', true)",
                    "UPDATE tenant_features SET enabled = true",
                    "INSERT INTO allowance_warnings (tenant_id, month) VALUES (:t, :m)"):
            with pytest.raises(DBAPIError), app.begin() as c:
                c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": str(mine)})
                c.execute(text(sql), {"t": str(mine), "m": MONTH})

    def test_the_warning_is_raised_once_a_month_at_80_percent_and_a_suspended_tenant_is_not_warned(self, owner, platform):
        """@tc TC-PLT02-008-P01"""
        near, low, held = run(_create(platform, f"LF{MARK}", allowance=1000)), run(_create(platform, f"LG{MARK}", allowance=1000)), run(_create(platform, f"LH{MARK}", allowance=1000))
        for tid, checks in ((near, 800), (low, 799), (held, 950)):
            _usage(owner, tid, checks)
        with owner.begin() as c:
            c.execute(text("UPDATE tenants SET status = 'suspended' WHERE id = :t"), {"t": str(held)})
        audits = []

        async def audit(actor, target, tenant_id, details):
            audits.append((target, details))

        svc = AllowanceWarningService(UnitOfWorkService(platform), AllowanceDatabaseRepository, audit, ClockService())
        mine = {near, low, held}
        first = [d for d in run(svc.run()) if d["tenant_id"] in mine]
        again = [d for d in run(svc.run()) if d["tenant_id"] in mine]
        assert [d["tenant_id"] for d in first] == [near] and again == []
        assert [a for a in audits if a[0] == str(near)][0][1]["percent"] == 80 and not [a for a in audits if a[0] in (str(low), str(held))]
        with owner.connect() as c:
            flags = {(str(r[0]), r[1]) for r in c.execute(text("SELECT tenant_id, month FROM allowance_warnings WHERE tenant_id IN (:a, :b, :c)"), {"a": str(near), "b": str(low), "c": str(held)})}
        assert flags == {(str(near), MONTH)}
