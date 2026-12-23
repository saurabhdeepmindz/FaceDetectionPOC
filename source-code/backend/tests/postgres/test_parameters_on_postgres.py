"""
@file     tests/postgres/test_parameters_on_postgres.py
@module   Tenant parameters
@description
  PostgreSQL tests of the parameter requests and values.
  In plain words: a tenant sees only its own requests and values; one request waits at a time; two decisions at once give one winner; an approval and the value in force are written together; the application role cannot write a value or delete a request.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT05-001, US-PLT05-002, US-PLT05-005, US-PLT05-007, US-PLT05-008
@subtask  ST-PLT05-005-BE-03
@owasp   A01 A04 A09 AC-SEC-PLT05-005
"""
import asyncio
import os
import sys
import uuid
from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import create_engine, text

from libs.audit import AuditAction
from libs.common import Principal, RoleCode
from libs.database import UnitOfWorkService, create_session_factory
from libs.parameters import (
    ParameterDecisionService,
    ParameterHistoryService,
    ParameterReaderService,
    ParameterRequestService,
    ParameterStoreDatabaseRepository,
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
            for table in ("parameter_values", "parameter_requests", "tenant_policy"):
                c.execute(text(f"DELETE FROM {table} WHERE tenant_id = :t"), {"t": str(tid)})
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


def _admin(tenant, who):
    return Principal(kind="user", subject_id=who, tenant_id=str(tenant), role=RoleCode.TENANT_ADMIN)


SUPER = Principal(kind="user", subject_id="s-1", tenant_id=None, role=RoleCode.PLATFORM_SUPER_ADMIN)


def _services():
    unit, audit = Split(), Audit()
    store = ParameterStoreDatabaseRepository
    return ParameterRequestService(unit, store, audit), ParameterDecisionService(unit, store, audit), ParameterHistoryService(unit, store, audit), ParameterReaderService(unit, store), audit, unit


class TestParametersOnPostgres:
    def test_request_approve_and_read_with_tenant_isolation(self, owner):
        """@tc TC-PLT05-005-P01"""
        a, b = run(_create(f"PA{MARK}")), run(_create(f"PB{MARK}"))
        asking, deciding, history, reader, audit, _ = _services()
        ua, ub = str(uuid.uuid4()), str(uuid.uuid4())

        async def flow():
            first = await asking.ask(_admin(a, ua), {"key": "dashboard_default_days", "value": 14, "reason": "Longer view"})
            seen = {"b_view": await asking.view(_admin(b, ub)), "waiting": next(i for i in (await asking.view(_admin(a, ua)))["items"] if i["key"] == "dashboard_default_days")["waiting"]["id"]}
            with pytest.raises(Exception) as dup:
                await asking.ask(_admin(a, ua), {"key": "dashboard_default_days", "value": 21, "reason": "Again"})
            seen["dup"] = dup.value.code
            seen["before"] = await reader.value_for(a, "dashboard_default_days")
            out = await deciding.approve(SUPER, first["id"], "fine")
            seen["approved"] = (out["state"], out["decided_by_id"], out["tenant"])
            seen["after_a"], seen["after_b"] = await reader.value_for(a, "dashboard_default_days"), await reader.value_for(b, "dashboard_default_days")
            seen["mine"] = [(i["key"], i["state"], i["decided_by"]) for i in (await history.read(_admin(a, ua), {}))["items"]]
            seen["b_history"] = (await history.read(_admin(b, ub), {}))["items"]
            seen["platform"] = [i["tenant"] for i in (await history.read(SUPER, {"tenant": str(a)}))["items"]]
            seen["queue"] = [i["state"] for i in (await deciding.queue(SUPER, {"state": "approved", "tenant": str(a)}))["items"]]
            with pytest.raises(Exception) as again:
                await deciding.approve(SUPER, first["id"])
            seen["again"] = again.value.code
            with pytest.raises(Exception) as other:
                await asking.withdraw(_admin(b, ub), first["id"])
            seen["other"] = other.value.code
            return first, seen

        first, seen = run(flow())
        assert seen["waiting"] == first["id"] and all(i["waiting"] is None and i["value"] == i["default"] for i in seen["b_view"]["items"])
        assert seen["dup"] == "PARAMETER_CONFLICT" and seen["before"] == 7 and seen["approved"] == ("approved", "s-1", f"Pg Co PA{MARK}")
        assert (seen["after_a"], seen["after_b"]) == (14, 7)
        assert seen["mine"] == [("dashboard_default_days", "approved", "Platform administrator")] and seen["b_history"] == [] and seen["platform"] == [f"Pg Co PA{MARK}"] and seen["queue"] == ["approved"]
        assert seen["again"] == "PARAMETER_CONFLICT" and seen["other"] == "PARAMETER_REQUEST_NOT_FOUND"
        assert [r["details"]["event"] for r in audit.rows] == ["parameter_change_requested", "parameter_change_approved"] and all(r["action"] == AuditAction.ADMIN_ACTION for r in audit.rows)
        with owner.begin() as c:
            row = c.execute(text("SELECT value, request_id, set_by FROM parameter_values WHERE tenant_id = :t AND key = 'dashboard_default_days'"), {"t": str(a)}).one()
        assert (row[0], row[1], row[2]) == ("14", first["id"], "s-1")

    def test_two_decisions_at_the_same_moment_give_one_winner(self, owner):
        """@tc TC-PLT05-005-P02"""
        a = run(_create(f"PC{MARK}"))
        asking, deciding, _, reader, _, _ = _services()

        async def race():
            first = await asking.ask(_admin(a, str(uuid.uuid4())), {"key": "export_row_limit", "value": 5000, "reason": "Smaller files"})
            results = await asyncio.gather(deciding.approve(SUPER, first["id"]), deciding.reject(SUPER, first["id"], "Not now"), deciding.approve(SUPER, first["id"]), return_exceptions=True)
            return results, await reader.value_for(a, "export_row_limit")

        results, value = run(race())
        won = [r for r in results if isinstance(r, dict)]
        assert len(won) == 1 and sum(1 for r in results if getattr(r, "code", "") == "PARAMETER_CONFLICT") == 2
        assert value == (5000 if won[0]["state"] == "approved" else 100_000)

    def test_a_direct_platform_change_expiry_and_the_waiting_rule(self, owner):
        """@tc TC-PLT05-009-P01"""
        a = run(_create(f"PD{MARK}"))
        asking, deciding, _, reader, _, _ = _services()

        async def flow():
            waiting = await asking.ask(_admin(a, "u-9"), {"key": "dashboard_default_days", "value": 14, "reason": "Longer view"})
            direct = await deciding.set_direct(SUPER, a, "check_retention_days", 60, "Shorter for ABC")
            return waiting, direct, await reader.effective(a)

        waiting, direct, effective = run(flow())
        assert direct["origin"] == "platform" and (effective["check_retention_days"], effective["dashboard_default_days"], effective["export_row_limit"]) == (60, 7, 100_000)
        with owner.begin() as c:
            c.execute(text("UPDATE parameter_requests SET requested_at = :old WHERE id = :i"), {"old": datetime.now(UTC) - timedelta(days=15), "i": waiting["id"]})
        assert run(deciding.expire_waiting()) >= 1 and run(deciding.expire_waiting()) == 0
        with owner.begin() as c:
            state = c.execute(text("SELECT state FROM parameter_requests WHERE id = :i"), {"i": waiting["id"]}).scalar_one()
        assert state == "expired" and run(reader.value_for(a, "dashboard_default_days")) == 7

    def test_the_application_role_cannot_write_a_value_or_delete_a_request(self, owner):
        """@tc TC-PLT05-001-P01"""
        a = run(_create(f"PE{MARK}"))
        with owner.begin() as c:
            rid = c.execute(text("INSERT INTO parameter_requests (tenant_id, key, old_value, new_value, reason, requested_by) VALUES (:t, 'dashboard_default_days', '7', '9', 'why', 'u') RETURNING id"), {"t": str(a)}).scalar_one()
        app = create_engine(_url("APP").replace("+psycopg_async", "+psycopg"))
        for sql in ("INSERT INTO parameter_values (tenant_id, key, value, request_id, set_by) VALUES (:t, 'dashboard_default_days', '9', :r, 'u')", "DELETE FROM parameter_requests WHERE id = :r"):
            with pytest.raises(Exception) as caught, app.begin() as c:
                c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": str(a)})
                c.execute(text(sql), {"t": str(a), "r": rid})
            assert "permission denied" in str(caught.value).lower()

    def test_an_approved_strictness_value_is_the_one_a_check_reads(self, owner):
        """@tc TC-PLT05-020-P01 - approval writes tenant_policy; the other three values keep their defaults"""
        from libs.policy import (  # a check reads the policy through this service
            PolicyService,
            PolicyValueDatabaseRepository,
        )

        a = run(_create(f"PF{MARK}"))
        asking, deciding, _, reader, _, unit = _services()

        async def flow():
            before = await reader.value_for(a, "match_threshold_pct")
            first = await asking.ask(_admin(a, "u-7"), {"key": "match_threshold_pct", "value": 48, "reason": "Fewer false accepts"})
            await deciding.approve(SUPER, first["id"])
            direct = await deciding.set_direct(SUPER, a, "min_face_px", 120, "Poor cameras at the gate")
            checks = await PolicyService(unit, PolicyValueDatabaseRepository, Audit()).values_for_checks(a)
            return before, direct, checks, await reader.effective(a)

        before, direct, checks, effective = run(flow())
        assert before == 42 and direct["new_value"] == 120
        assert (checks.match_threshold, checks.min_face_px, checks.max_head_angle_deg, checks.liveness_threshold) == (0.48, 120, 25, 0.58)
        assert (effective["match_threshold_pct"], effective["min_face_px"], effective["liveness_threshold_pct"]) == (48, 120, 58)

    def test_an_approved_gate_limit_is_mirrored_into_its_column_and_read_by_a_check(self, owner):
        """@tc TC-PLT05-030-P01 - approval and a direct set write the tenant_policy column; the four older values keep their defaults; the liveness floor is 45"""
        from libs.policy import PolicyService, PolicyValueDatabaseRepository

        a = run(_create(f"PK{MARK}"))
        asking, deciding, _, reader, _, unit = _services()

        async def flow():
            first = await asking.ask(_admin(a, "u-7"), {"key": "max_pitch_deg", "value": 35, "reason": "Photos from phones"})
            await deciding.approve(SUPER, first["id"])
            await deciding.set_direct(SUPER, a, "min_face_height_percent", 15, "Photos from phones in the field")
            low = await deciding.set_direct(SUPER, a, "liveness_threshold_pct", 45, "Floor of the platform")
            checks = await PolicyService(unit, PolicyValueDatabaseRepository, Audit()).values_for_checks(a)
            return low, checks, await reader.effective(a)

        low, checks, effective = run(flow())
        assert low["new_value"] == 45
        assert (checks.max_pitch_deg, checks.min_face_height_percent, checks.max_yaw_deg) == (35, 15, None)
        assert (checks.match_threshold, checks.min_face_px, checks.max_head_angle_deg, checks.liveness_threshold) == (0.42, 80, 25, 0.45)
        assert (effective["max_pitch_deg"], effective["min_face_height_percent"], effective["max_roll_deg"]) == (35, 15, 20)


class TestDecisionNoticeOnPostgres:
    def test_the_notice_belongs_to_the_asker_and_is_dismissed_once(self, owner):
        """@tc TC-PLT05-009-P01"""
        a, b = run(_create(f"PG{MARK}")), run(_create(f"PH{MARK}"))
        asking, deciding, _, _, _, _ = _services()
        ua, ub, other = str(uuid.uuid4()), str(uuid.uuid4()), str(uuid.uuid4())

        async def flow():
            first = await asking.ask(_admin(a, ua), {"key": "dashboard_default_days", "value": 14, "reason": "Longer view"})
            before = (await asking.view(_admin(a, ua)))["notices"]
            await deciding.approve(SUPER, first["id"])
            seen = {"before": before, "asker": [n["id"] for n in (await asking.view(_admin(a, ua)))["notices"]], "colleague": (await asking.view(_admin(a, other)))["notices"], "tenant_b": (await asking.view(_admin(b, ub)))["notices"]}
            with pytest.raises(Exception) as foreign:
                await asking.dismiss(_admin(b, ub), first["id"])
            seen["foreign"] = foreign.value.code
            await asking.dismiss(_admin(a, ua), first["id"])
            seen["after"] = (await asking.view(_admin(a, ua)))["notices"]
            with pytest.raises(Exception) as twice:
                await asking.dismiss(_admin(a, ua), first["id"])
            seen["twice"] = twice.value.code
            return first, seen

        first, seen = run(flow())
        assert seen["before"] == [] and seen["asker"] == [first["id"]] and seen["colleague"] == [] and seen["tenant_b"] == [] and seen["after"] == []
        assert seen["foreign"] == "PARAMETER_REQUEST_NOT_FOUND" and seen["twice"] == "PARAMETER_REQUEST_NOT_FOUND"
