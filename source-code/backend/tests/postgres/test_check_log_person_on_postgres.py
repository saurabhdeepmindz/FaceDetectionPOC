"""
@file     tests/postgres/test_check_log_person_on_postgres.py
@module   Tenant dashboard
@description
  PostgreSQL tests of the person on the check log.
  In plain words: a check keeps the matched person's outside ID and the match score; the tenant reads the name from its own directory; the kind and search filters work; erasing the person clears the outside ID from every earlier check (the application role may update that one column and no other); another tenant sees nothing.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-020, US-TEN01-021
@subtask  ST-TEN01-020-BE-05
@owasp   A01 A04
"""
import asyncio
import os
import sys
import uuid
from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import ProgrammingError

from libs.audit import CheckLogFilter, CheckLogReadDatabaseRepository
from libs.common import TenantScope
from libs.database import UnitOfWorkService, create_session_factory
from libs.employees import EmployeeErasureDatabaseRepository
from libs.telemetry import DashboardReadDatabaseRepository, Window

pytestmark = pytest.mark.skipif("FDAPI_PG_APP_URL" not in os.environ, reason="needs the PostgreSQL gate")
A, B = uuid.UUID("00000000-0000-4000-8000-0000000000c1"), uuid.UUID("00000000-0000-4000-8000-0000000000c2")


def run(coro):
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())  # psycopg async needs the selector loop
    return asyncio.run(coro)


def _url(name):
    return os.environ[f"FDAPI_PG_{name}_URL"].strip()


@pytest.fixture()
def world():
    owner = create_engine(_url("OWNER"))
    with owner.begin() as c:
        for gone in ("deletion_records", "check_log", "face_templates", "employees"):
            c.execute(text(f"DELETE FROM {gone} WHERE tenant_id IN (:a, :b)"), {"a": str(A), "b": str(B)})
        c.execute(text("DELETE FROM tenants WHERE id IN (:a, :b)"), {"a": str(A), "b": str(B)})
        for t in (A, B):
            c.execute(text("INSERT INTO tenants (id, name) VALUES (:t, 'x')"), {"t": str(t)})
        for who, name in (("E-1", "Raja"), ("E-2", "Meera")):
            c.execute(text("INSERT INTO employees (id, tenant_id, group_id, external_user_id, full_name, metadata, is_active) VALUES (:i, :t, 'g1', :e, :n, '{}', true)"),
                      {"i": str(uuid.uuid4()), "t": str(A), "e": who, "n": name})
        now = datetime.now(UTC)
        insert = text("INSERT INTO check_log (occurred_at, tenant_id, key_prefix, group_id, call, outcome, reason_code, request_id, timings_ms, gate_figures, photos_count, is_test, external_user_id, match_score) "
                      "VALUES (:at, :t, 'fdk_pg', 'g1', :c, :o, :r, :rid, CAST('{\"total\": 100}' AS json), CAST('{}' AS json), 1, false, :p, :s)")
        rows = [("verify", "matched", None, "pc-1", "E-1", 0.93), ("identify", "matched", None, "pc-2", "E-2", 0.88), ("identify", "not_matched", None, "pc-3", None, 0.54),
                ("verify", "refused", "ROAMING_TOO_FAR", "pc-4", None, None), ("verify", "refused", "SPOOF_DETECTED_PASSIVE_PAD", "pc-5", None, None)]
        for n, (call, outcome, reason, rid, person, score) in enumerate(rows):
            c.execute(insert, {"at": now - timedelta(minutes=n), "t": str(A), "c": call, "o": outcome, "r": reason, "rid": rid, "p": person, "s": score})
    yield owner, now
    with owner.begin() as c:
        for gone in ("deletion_records", "check_log", "face_templates", "employees"):
            c.execute(text(f"DELETE FROM {gone} WHERE tenant_id IN (:a, :b)"), {"a": str(A), "b": str(B)})
        c.execute(text("DELETE FROM tenants WHERE id IN (:a, :b)"), {"a": str(A), "b": str(B)})


async def _read(tenant, now, **kw):
    out = []

    async def act(session):
        repo = CheckLogReadDatabaseRepository(session)
        out.append(await repo.page(CheckLogFilter(now - timedelta(hours=1), now + timedelta(hours=1), **kw), None, 50))

    await UnitOfWorkService(create_session_factory(_url("APP"))).run(TenantScope.for_tenant(str(tenant), "u-1"), [act])
    return out[0]


async def _dash(tenant, now):
    out = []

    async def act(session):
        repo = DashboardReadDatabaseRepository(session)
        w = Window(now - timedelta(hours=1), now + timedelta(hours=1))
        out.append((await repo.figures(w), await repo.enrolled()))

    await UnitOfWorkService(create_session_factory(_url("APP"))).run(TenantScope.for_tenant(str(tenant), "u-1"), [act])
    return out[0]


class TestCheckLogPersonOnPostgres:
    def test_the_tenant_reads_the_person_name_score_filters_and_counts_and_another_tenant_sees_nothing(self, world):
        """@tc TC-TEN01-021-P01"""
        _, now = world
        rows = {r.request_id: r for r in run(_read(A, now))}
        assert (rows["pc-1"].external_user_id, rows["pc-1"].person_name, rows["pc-1"].match_score) == ("E-1", "Raja", 0.93)
        assert rows["pc-3"].external_user_id is None and rows["pc-3"].match_score == 0.54
        assert {r.request_id for r in run(_read(A, now, kind="passed"))} == {"pc-1", "pc-2"}
        assert {r.request_id for r in run(_read(A, now, kind="roaming"))} == {"pc-4"} and {r.request_id for r in run(_read(A, now, kind="spoof"))} == {"pc-5"}
        assert {r.request_id for r in run(_read(A, now, search="raja"))} == {"pc-1"} and {r.request_id for r in run(_read(A, now, search="ROAMING"))} == {"pc-4"} and {r.request_id for r in run(_read(A, now, search="pc-2"))} == {"pc-2"}
        assert run(_read(A, now, search="100%")) == [] and run(_read(B, now)) == []
        figures, enrolled = run(_dash(A, now))
        assert (figures.matched, figures.not_matched, figures.roaming, figures.spoof, figures.refused) == (2, 1, 1, 1, 1) and enrolled == 2
        assert run(_dash(B, now))[1] == 0

    def test_erasing_a_person_clears_the_outside_id_from_earlier_checks_and_nothing_else_is_updatable(self, world):
        """@tc TC-TEN01-021-P02"""
        owner, now = world

        async def erase():
            async def act(session):
                repo = EmployeeErasureDatabaseRepository(session)
                emp = await repo.find(A, "g1", "E-1")
                await repo.erase(A, emp, "u-1", "console")

            await UnitOfWorkService(create_session_factory(_url("APP"))).run(TenantScope.for_tenant(str(A), "u-1"), [act])

        run(erase())
        rows = {r.request_id: r for r in run(_read(A, now))}
        assert rows["pc-1"].external_user_id is None and rows["pc-1"].person_name is None and rows["pc-1"].match_score == 0.93
        assert rows["pc-2"].external_user_id == "E-2" and rows["pc-2"].person_name == "Meera"
        engine = create_engine(_url("APP"))
        with pytest.raises(ProgrammingError), engine.begin() as c:
            c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": str(A)})
            c.execute(text("UPDATE check_log SET outcome = 'matched' WHERE request_id = 'pc-3'"))
