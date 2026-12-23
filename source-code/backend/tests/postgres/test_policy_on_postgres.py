"""
@file     tests/postgres/test_policy_on_postgres.py
@module   Match policy
@description
  PostgreSQL tests of the tenant policy row.
  In plain words: a tenant saves and reads its four values, another tenant keeps the defaults and cannot see them, and a check reads the saved values.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-001, US-TEN06-002, US-TEN06-013
@subtask  ST-TEN06-002-BE-08
@owasp   A01 A04 AC-SEC-TEN-13-01
"""
import asyncio
import os
import sys
import uuid

import pytest
from sqlalchemy import create_engine, text

from libs.common import BaseApiException, Principal, RoleCode, TenantScope
from libs.database import UnitOfWorkService, create_session_factory
from libs.policy import DEFAULT_VALUES, PolicyService, PolicyValueDatabaseRepository, PolicyValues
from libs.policy.models.policy_values_model import GATE_STANDARD
from libs.tenants import TenantDatabaseRepository, TenantModel

pytestmark = pytest.mark.skipif("FDAPI_PG_APP_URL" not in os.environ, reason="needs the PostgreSQL gate")
MARK = uuid.uuid4().hex[:8]
CREATED = []
GOOD = {"match_threshold": 0.45, "min_face_px": 90, "max_head_angle_deg": 20, "liveness_threshold": 0.8}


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
            c.execute(text("DELETE FROM tenant_policy WHERE tenant_id = :t"), {"t": str(tid)})
            c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": str(tid)})


async def _create(code):
    async with create_session_factory(_url("PLATFORM"))() as session:
        tenant = await TenantDatabaseRepository(session).insert(TenantModel(name="Pg Co " + code, short_code=code, delivery_type="cloud_hosted", region="ap-south-1", primary_contact="R"))
        await session.commit()
        CREATED.append(tenant.id)
        return tenant.id


class _Audit:
    def __init__(self):
        self.rows = []

    async def record(self, actor, action, target, result, tenant_id=None, details=None):
        self.rows.append(details)


def _service(audit=None):
    return PolicyService(UnitOfWorkService(create_session_factory(_url("APP"))), PolicyValueDatabaseRepository, audit or _Audit())


class TestPolicyOnPostgres:
    def test_a_tenant_saves_and_reads_its_values_and_a_check_reads_them(self, owner):
        """@tc TC-TEN06-002-P09"""
        t = run(_create(f"PA{MARK}"))
        admin = Principal(kind="user", subject_id="u-1", tenant_id=str(t), role=RoleCode.TENANT_ADMIN)
        audit = _Audit()
        svc = _service(audit)
        assert run(svc.read(admin))["is_default"] is True
        saved = run(svc.save(admin, GOOD))
        assert saved["policy"] == {**GOOD, **GATE_STANDARD} and saved["changed"] and saved["last_change"]["by"] == "u-1"
        assert run(svc.read(admin))["policy"] == {**GOOD, **GATE_STANDARD}  # R133: nine values; a gate limit nobody set shows the standard
        assert run(svc.values_for_checks(t)) == PolicyValues(**GOOD)
        assert run(svc.save(admin, GOOD))["changed"] == []
        assert [d["field"] for d in audit.rows] == ["match_threshold", "min_face_px", "max_head_angle_deg", "liveness_threshold"]

    def test_another_tenant_keeps_the_defaults_and_cannot_read_or_change_the_row(self, owner):
        """@tc TC-TEN06-001-S09"""
        a, b = run(_create(f"PB{MARK}")), run(_create(f"PC{MARK}"))
        run(_service().save(Principal(kind="user", subject_id="u-1", tenant_id=str(a), role=RoleCode.TENANT_ADMIN), GOOD))
        assert run(_service().values_for_checks(b)) == DEFAULT_VALUES

        async def foreign():
            async def act(session):
                repo = PolicyValueDatabaseRepository(session)
                assert await repo.get(a) is None  # row-level security hides it
                await repo.put(a, PolicyValues(**GOOD), "evil")

            await UnitOfWorkService(create_session_factory(_url("APP"))).run(TenantScope.for_tenant(str(b), "u-2"), [act])

        with pytest.raises(BaseApiException):
            run(foreign())
        with owner.begin() as c:
            assert c.execute(text("SELECT updated_by FROM tenant_policy WHERE tenant_id = :t"), {"t": str(a)}).scalar() == "u-1"

    def test_the_five_gate_limits_are_saved_read_back_cleared_and_kept_apart_per_tenant(self, owner):
        """@tc TC-TEN06-020-P10"""
        a, b = run(_create(f"PG{MARK}")), run(_create(f"PH{MARK}"))
        admin = Principal(kind="user", subject_id="u-1", tenant_id=str(a), role=RoleCode.TENANT_ADMIN)
        svc = _service()
        run(svc.save(admin, {**GOOD, "max_pitch_deg": 35, "min_face_height_percent": 15}))
        got = run(svc.values_for_checks(a))
        assert (got.max_pitch_deg, got.min_face_height_percent, got.max_yaw_deg) == (35, 15, None)
        assert run(svc.values_for_checks(b)).max_pitch_deg is None  # another tenant keeps the standard
        run(svc.save(admin, {**GOOD, "max_pitch_deg": None}))
        assert run(svc.values_for_checks(a)).max_pitch_deg is None
        with owner.begin() as c:
            row = c.execute(text("SELECT min_face_height_percent, max_pitch_deg FROM tenant_policy WHERE tenant_id = :t"), {"t": str(a)}).first()
        assert tuple(row) == (15, None)
