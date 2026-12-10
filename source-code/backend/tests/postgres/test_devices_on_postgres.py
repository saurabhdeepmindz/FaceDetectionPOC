"""
@file     tests/postgres/test_devices_on_postgres.py
@module   Device registry
@description
  PostgreSQL tests of the device registry.
  In plain words: a tenant sees only its own devices; a pairing code works once, in time, for a device that is pending; two devices racing for one code give one winner; revoking forgets the code and the key; the application role cannot delete a device.
@author   Project team
@version  0.1.0
@lld      EPIC-API-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API10-003, US-API10-004
@subtask  ST-API10-003-BE-09
@owasp   A01 A02 A04
"""
import asyncio
import os
import sys
import uuid

import pytest
from sqlalchemy import create_engine, text

from libs.common import ClockService, Principal, RoleCode
from libs.database import UnitOfWorkService, create_session_factory
from libs.devices import DevicePairingService, DeviceService, DeviceStoreDatabaseRepository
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


class TestDevicesOnPostgres:
    def test_register_pair_and_isolation(self, owner):
        """@tc TC-API10-003-P01"""
        a, b = run(_create(f"PG{MARK}")), run(_create(f"PH{MARK}"))
        svc, pairing, audit = _services()
        who = str(uuid.uuid4())

        async def flow():
            made = await svc.register(_admin(a, who), {"name": "Front desk", "type": "usb_camera"})
            seen = {"b_list": (await svc.list(_admin(b)))["items"], "a_list": [i["name"] for i in (await svc.list(_admin(a)))["items"]]}
            for call in (svc.revoke(_admin(b), made["id"]), svc.rename(_admin(b), made["id"], "Mine")):
                with pytest.raises(Exception) as e:
                    await call
                seen.setdefault("other", []).append(e.value.code)
            got = await pairing.pair(made["pairing_code"], "10.1.1.1")
            seen["paired"] = got
            with pytest.raises(Exception) as again:
                await pairing.pair(made["pairing_code"], "10.1.1.2")
            seen["again"] = again.value.code
            seen["row"] = (await svc.list(_admin(a)))["items"][0]
            return made, seen

        made, seen = run(flow())
        assert seen["b_list"] == [] and seen["a_list"] == ["Front desk"] and seen["other"] == ["DEVICE_NOT_FOUND", "DEVICE_NOT_FOUND"]
        assert seen["paired"]["device_key"].startswith("fdd_") and seen["again"]
        assert seen["row"]["status"] == "active" and seen["row"]["key_id"] and seen["row"]["paired_at"]
        assert [r["details"]["event"] for r in audit.rows] == ["device_registered", "device_paired"] and audit.rows[1]["tenant_id"] == a
        with owner.begin() as c:
            row = c.execute(text("SELECT status, pairing_hash, pairing_expires_at, key_hash FROM devices WHERE id = :i"), {"i": made["id"]}).one()
        assert row[0] == "active" and row[1] is None and row[2] is None and len(row[3]) == 64 and seen["paired"]["device_key"] not in str(row)

    def test_two_devices_racing_for_one_code_give_one_winner(self, owner):
        """@tc TC-API10-004-P01"""
        a = run(_create(f"PI{MARK}"))
        svc, pairing, _ = _services()

        async def race():
            made = await svc.register(_admin(a), {"name": "Race", "type": "ip_camera"})
            return await asyncio.gather(*[pairing.pair(made["pairing_code"], f"10.2.2.{i}") for i in range(5)], return_exceptions=True)

        results = run(race())
        assert sum(1 for r in results if isinstance(r, dict)) == 1 and sum(1 for r in results if isinstance(r, Exception)) == 4

    def test_an_expired_code_and_a_revoked_device_cannot_pair_and_revoke_forgets_secrets(self, owner):
        """@tc TC-API10-004-P02"""
        a = run(_create(f"PJ{MARK}"))
        svc, pairing, _ = _services()

        async def flow():
            late = await svc.register(_admin(a), {"name": "Late", "type": "mobile"})
            gone = await svc.register(_admin(a), {"name": "Gone", "type": "mobile"})
            await svc.revoke(_admin(a), gone["id"])
            return late, gone

        late, gone = run(flow())
        with owner.begin() as c:
            c.execute(text("UPDATE devices SET pairing_expires_at = now() - interval '1 minute' WHERE id = :i"), {"i": late["id"]})
            forgot = c.execute(text("SELECT status, pairing_hash, key_hash FROM devices WHERE id = :i"), {"i": gone["id"]}).one()
        assert tuple(forgot) == ("revoked", None, None)

        async def tries():
            out = []
            for code in (late["pairing_code"], gone["pairing_code"]):
                with pytest.raises(Exception) as e:
                    await pairing.pair(code, "10.3.3.3")
                out.append(e.value.code)
            return out

        assert len(set(run(tries()))) == 1

    def test_the_application_role_cannot_delete_and_the_platform_cannot_insert(self, owner):
        """@tc TC-API10-003-P02"""
        a = run(_create(f"PK{MARK}"))
        svc, _, _ = _services()
        made = run(svc.register(_admin(a), {"name": "Keep", "type": "usb_camera"}))
        app = create_engine(_url("APP"))
        with pytest.raises(Exception) as e, app.begin() as c:
            c.execute(text("DELETE FROM devices WHERE id = :i"), {"i": made["id"]})
        assert "permission denied" in str(e.value).lower()
        platform = create_engine(_url("PLATFORM"))
        with pytest.raises(Exception) as p, platform.begin() as c:
            c.execute(text("INSERT INTO devices (id, tenant_id, name, device_type, created_by) VALUES (:i, :t, 'x', 'mobile', 'z')"), {"i": str(uuid.uuid4()), "t": str(a)})
        assert "permission denied" in str(p.value).lower()
