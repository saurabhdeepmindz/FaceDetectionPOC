"""
@file     tests/postgres/test_device_keys_on_postgres.py
@module   Device registry
@description
  PostgreSQL tests of the device key on the request path.
  In plain words: the application role, with no tenant bound, finds only the one device whose key id the server declared; an active device is marked seen; a revoked device is refused; the check log names the device of a call.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-006, US-API10-007
@subtask  ST-API10-006-BE-02
@owasp   A01 A02 A04
"""
import asyncio
import os
import sys
import uuid

import pytest
from sqlalchemy import create_engine, text

from libs.api_keys import KeyVerificationService
from libs.audit.repositories.check_log_read.contract import CheckLogFilter
from libs.audit.repositories.check_log_read.database import CheckLogReadDatabaseRepository
from libs.common import ClockService, Principal, RoleCode, TenantScope, UnauthorizedException
from libs.database import UnitOfWorkService, create_session_factory
from libs.devices import (
    DeviceKeyLookup,
    DeviceLimitReader,
    DevicePairingService,
    DeviceService,
    DeviceStoreDatabaseRepository,
)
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
            c.execute(text("DELETE FROM devices WHERE tenant_id = :t"), {"t": str(tid)})
            c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": str(tid)})


class Audit:
    def __init__(self):
        self.rows = []

    async def record(self, **row):
        self.rows.append(row)


class Split:
    """Tenant scopes use the application connection, platform scopes the platform connection (as the console does with SET ROLE)."""

    def __init__(self):
        self.app, self.platform = UnitOfWorkService(create_session_factory(_url("APP"))), UnitOfWorkService(create_session_factory(_url("PLATFORM")))

    async def run(self, scope, steps):
        await (self.platform if scope.is_platform else self.app).run(scope, steps)


async def _create(code):
    async with create_session_factory(_url("PLATFORM"))() as session:
        tenant = await TenantDatabaseRepository(session).insert(TenantModel(name="Pg Co " + code, short_code=code, delivery_type="cloud_hosted", region="ap-south-1", primary_contact="R"))
        await session.commit()
        CREATED.append(tenant.id)
        return tenant.id


def _admin(tenant, who="u-1"):
    return Principal(kind="user", subject_id=who, tenant_id=str(tenant), role=RoleCode.TENANT_ADMIN)


def _services():
    unit, audit, clock = Split(), Audit(), ClockService()
    store = DeviceStoreDatabaseRepository
    return DeviceService(unit, store, audit, clock), DevicePairingService(unit, store, audit, clock), audit


class TestDeviceKeysOnPostgres:
    def test_the_request_path_finds_only_the_declared_key_and_marks_it_seen(self, owner):
        """@tc TC-API10-006-P01"""
        a = run(_create(f"PL{MARK}"))
        svc, pairing, _ = _services()
        lookup = DeviceKeyLookup(create_session_factory(_url("APP")), DeviceStoreDatabaseRepository)

        async def flow():
            first = await svc.register(_admin(a), {"name": "One", "type": "usb_camera"})
            second = await svc.register(_admin(a), {"name": "Two", "type": "usb_camera"})
            k1, k2 = (await pairing.pair(first["pairing_code"], "10.4.4.1"))["device_key"], (await pairing.pair(second["pairing_code"], "10.4.4.2"))["device_key"]
            who = await KeyVerificationService(lookup).verify(k1)
            seen = {"who": (who.tenant_id, who.subject_id, sorted(who.scopes)), "unknown": await lookup.find_by_key_id("fdd_nothing")}
            with pytest.raises(UnauthorizedException):
                await KeyVerificationService(lookup).verify(k1.split(".")[0] + ".wrong")
            await svc.revoke(_admin(a), first["id"])
            with pytest.raises(UnauthorizedException):
                await KeyVerificationService(lookup).verify(k1)
            seen["revoked"] = (await lookup.find_by_key_id(k1.split(".")[0]))["status"]
            seen["second_ok"] = (await KeyVerificationService(lookup).verify(k2)).subject_id == k2.split(".")[0]
            return first, second, k1, k2, seen

        first, second, k1, k2, seen = run(flow())
        assert seen["who"] == (str(a), k1.split(".")[0], ["recognize"]) and seen["unknown"] is None and seen["revoked"] == "revoked" and seen["second_ok"]
        with owner.begin() as c:
            rows = {r[0]: r[1] for r in c.execute(text("SELECT id::text, last_seen_at FROM devices WHERE tenant_id = :t"), {"t": str(a)})}
        assert rows[first["id"]] is not None and rows[second["id"]] is not None
        app = create_engine(_url("APP"))
        with app.begin() as c:
            assert c.execute(text("SELECT count(*) FROM devices")).scalar_one() == 0  # nothing declared, nothing visible

    def test_the_check_log_names_the_device_of_a_call(self, owner):
        """@tc TC-API10-007-P01"""
        a = run(_create(f"PM{MARK}"))
        svc, pairing, _ = _services()

        async def flow():
            made = await svc.register(_admin(a), {"name": "Front desk camera", "type": "usb_camera"})
            key = (await pairing.pair(made["pairing_code"], "10.5.5.1"))["device_key"]
            return key.split(".")[0]

        key_id = run(flow())
        with owner.begin() as c:
            for who, rid in ((key_id, "r-dev"), ("fd_plain_key", "r-key")):
                c.execute(text("INSERT INTO check_log (occurred_at, tenant_id, key_prefix, group_id, call, outcome, request_id, timings_ms, gate_figures, photos_count, is_test) VALUES (now(), :t, :k, 'g', 'verify', 'match', :r, '{}', '{}', 1, false)"), {"t": str(a), "k": who, "r": f"{rid}-{MARK}"})
        from datetime import UTC, datetime, timedelta

        async def read():
            out = []

            async def act(session):
                now = datetime.now(UTC)
                out.extend(await CheckLogReadDatabaseRepository(session).page(CheckLogFilter(now - timedelta(hours=1), now + timedelta(hours=1)), None, 10))

            await UnitOfWorkService(create_session_factory(_url("APP"))).run(TenantScope.for_tenant(str(a), "u-1"), [act])
            return out

        names = {e.request_id: e.device_name for e in run(read())}
        assert names == {f"r-dev-{MARK}": "Front desk camera", f"r-key-{MARK}": None}


class TestDeviceLimitOnPostgres:
    def test_a_device_limit_is_saved_and_read_on_the_request_path(self, owner):
        """@tc TC-API10-008-P01"""
        a = run(_create(f"PN{MARK}"))
        svc, pairing, audit = _services()
        reader = DeviceLimitReader(create_session_factory(_url("APP")), DeviceStoreDatabaseRepository)

        async def flow():
            made = await svc.register(_admin(a), {"name": "Limited", "type": "usb_camera"})
            kid = (await pairing.pair(made["pairing_code"], "10.6.6.1"))["device_key"].split(".")[0]
            before = await reader.limit_for(kid)
            done = await svc.set_limit(_admin(a), made["id"], 45)
            fresh = await DeviceLimitReader(create_session_factory(_url("APP")), DeviceStoreDatabaseRepository).limit_for(kid)
            cleared = await svc.set_limit(_admin(a), made["id"], None)
            return before, done["rate_limit_per_minute"], fresh, cleared["rate_limit_per_minute"]

        before, saved, fresh, cleared = run(flow())
        assert (before, saved, fresh, cleared) == (None, 45, 45, None)
        assert [r["details"]["event"] for r in audit.rows].count("device_limit_changed") == 2
