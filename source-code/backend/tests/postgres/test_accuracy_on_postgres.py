"""
@file     tests/postgres/test_accuracy_on_postgres.py
@module   Accuracy and speed dashboard
@description
  PostgreSQL tests of the evaluation tables and the live speed read.
  In plain words: a tenant reads its own runs, results and curve points and the live figures and step times of its own checks; another tenant sees none of it; the application role cannot write the evaluation tables.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-001, US-TEN10-002, US-TEN10-003
@subtask  ST-TEN10-003-BE-05
@owasp   A01 A04 A08 AC-SEC-TEN-17-10
"""
import asyncio
import os
import sys
import uuid
from datetime import UTC, date, datetime, timedelta

import pytest
from sqlalchemy import create_engine, text

from libs.common import TenantScope
from libs.database import UnitOfWorkService, create_session_factory
from libs.telemetry import (
    AccuracyReadDatabaseRepository,
    EvaluationRunService,
    EvaluationScoringService,
    EvaluationWriteDatabaseRepository,
    Trial,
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
            for table in ("evaluation_points", "evaluation_results", "evaluation_runs", "check_log"):
                c.execute(text(f"DELETE FROM {table} WHERE tenant_id = :t"), {"t": str(tid)})
            c.execute(text("DELETE FROM tenants WHERE id = :t"), {"t": str(tid)})


async def _create(code):
    async with create_session_factory(_url("PLATFORM"))() as session:
        tenant = await TenantDatabaseRepository(session).insert(TenantModel(name="Pg Co " + code, short_code=code, delivery_type="cloud_hosted", region="ap-south-1", primary_contact="R"))
        await session.commit()
        CREATED.append(tenant.id)
        return tenant.id


async def _read(tenant, start, end):
    out = []

    async def act(session):
        repo = AccuracyReadDatabaseRepository(session)
        runs = await repo.runs(10)
        first = runs[0].run_id if runs else None
        out.append((runs, await repo.results(first) if first else {}, await repo.points(first) if first else [], await repo.live(start, end), await repo.steps(start, end)))

    await UnitOfWorkService(create_session_factory(_url("APP"))).run(TenantScope.for_tenant(str(tenant), "u-1"), [act])
    return out[0]


class TestAccuracyOnPostgres:
    def test_a_tenant_reads_its_own_runs_curves_and_live_figures_and_no_other(self, owner):
        """@tc TC-TEN10-003-P01"""
        a, b = run(_create(f"EA{MARK}")), run(_create(f"EB{MARK}"))
        now = datetime.now(UTC)
        with owner.begin() as c:
            run_id = c.execute(text("INSERT INTO evaluation_runs (tenant_id, kind, run_date, dataset_label, genuine_trials, impostor_trials, attack_trials, bona_fide_trials, model_version, result_digest) "
                                    "VALUES (:t, 'accuracy', :d, 'ABC set', 100, 200, 50, 50, 'm1', 'x') RETURNING id"), {"t": str(a), "d": date.today()}).scalar_one()
            c.execute(text("INSERT INTO evaluation_results (run_id, metric, tenant_id, value) VALUES (:r, 'far', :t, 0.04), (:r, 'frr', :t, 1.8)"), {"r": run_id, "t": str(a)})
            c.execute(text("INSERT INTO evaluation_points (run_id, curve, x, tenant_id, a, b) VALUES (:r, 'threshold', 0.5, :t, 0.04, 1.8), (:r, 'threshold', 0.4, :t, 0.4, 1.3), (:r, 'spoof', 0.7, :t, 1.0, 2.0)"), {"r": run_id, "t": str(a)})
            insert = text("INSERT INTO check_log (occurred_at, tenant_id, key_prefix, group_id, call, outcome, reason_code, request_id, timings_ms, gate_figures, photos_count, is_test) "
                          "VALUES (:at, :t, 'fdk_pg', 'g', :c, :o, NULL, :rid, CAST(:tm AS json), CAST('{}' AS json), 1, :test)")
            for n, (call, outcome, tm, test) in enumerate([("verify", "matched", '{"total": 100, "capture": 10}', False), ("verify", "matched", '{"total": 200, "capture": 30}', False), ("verify", "error", '{"total": 5}', False),
                                                          ("verify", "matched", '{"total": 900, "capture": 900}', True), ("enroll", "enrolled", '{"total": 900}', False)]):
                c.execute(insert, {"at": now - timedelta(minutes=n), "t": str(a), "c": call, "o": outcome, "rid": f"acc-{MARK}-{n}", "tm": tm, "test": test})
        runs, results, points, live, steps = run(_read(a, now - timedelta(hours=1), now + timedelta(hours=1)))
        assert [(r.kind, r.dataset_label, r.genuine_trials, r.model_version) for r in runs] == [("accuracy", "ABC set", 100, "m1")]
        assert results == {"far": 0.04, "frr": 1.8}
        assert [(p.curve, p.x) for p in points] == [("spoof", 0.7), ("threshold", 0.4), ("threshold", 0.5)]
        assert (live.checks, live.errors, live.avg_ms) == (2, 1, 150.0) and live.p95_ms is not None and 190 <= live.p95_ms <= 200
        assert [(s.step, s.avg_ms) for s in steps] == [("capture", 20.0)]
        other = run(_read(b, now - timedelta(hours=1), now + timedelta(hours=1)))
        assert other[0] == [] and other[1] == {} and other[2] == [] and (other[3].checks, other[3].errors) == (0, 0) and other[4] == []

    def test_the_application_role_cannot_write_the_evaluation_tables(self, owner):
        """@tc TC-TEN10-006-P01"""
        a = run(_create(f"EC{MARK}"))
        app = create_engine(_url("APP").replace("+psycopg_async", "+psycopg"))
        with pytest.raises(Exception) as caught, app.begin() as c:
            c.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": str(a)})
            c.execute(text("INSERT INTO evaluation_runs (tenant_id, kind, run_date, dataset_label, model_version, result_digest) VALUES (:t, 'accuracy', :d, 'x', 'm', 'x')"), {"t": str(a), "d": date.today()})
        assert "permission denied" in str(caught.value).lower()

    def test_the_evaluation_command_stores_a_run_the_dashboard_reads_and_a_failure_leaves_none(self, owner):
        """@tc TC-TEN10-006-E01"""
        a = run(_create(f"EW{MARK}"))
        owner_url = _url("OWNER").replace("postgresql+psycopg://", "postgresql+psycopg_async://")
        audited = []

        async def audit(who, tenant, event, details):
            audited.append(event)

        service = EvaluationRunService(UnitOfWorkService(create_session_factory(owner_url)), EvaluationWriteDatabaseRepository, audit)
        trials = [Trial("genuine", 0.9), Trial("genuine", 0.4), Trial("impostor", 0.2), Trial("impostor", 0.6), Trial("attack", 0.3), Trial("bona_fide", 0.8)]
        run_id = run(service.run("ops", a, "ABC set", "m1", trials))
        runs, results, points, _, _ = run(_read(a, datetime.now(UTC) - timedelta(hours=1), datetime.now(UTC)))
        assert [(r.run_id, r.kind, r.dataset_label, r.genuine_trials, r.impostor_trials, r.attack_trials, r.bona_fide_trials) for r in runs] == [(run_id, "accuracy", "ABC set", 2, 2, 1, 1)]
        assert results == {"far": 50.0, "frr": 50.0, "apcer": 0.0, "bpcer": 0.0} and len(points) == 38 and audited == ["evaluation_run_started", "evaluation_run_stored"]
        with owner.begin() as c:
            digest = c.execute(text("SELECT result_digest FROM evaluation_runs WHERE id = :i"), {"i": run_id}).scalar_one()
        scored = EvaluationScoringService().score(trials, 0.5, 0.5)
        assert digest == EvaluationScoringService.digest("ABC set", "m1", scored.counts, scored.results, scored.points)
        # a bad point (a curve name that the table refuses) rolls the whole run back
        before = len(run(_read(a, datetime.now(UTC), datetime.now(UTC)))[0])
        broken = EvaluationScoringService()
        broken.score = lambda *x: type(scored)(scored.counts, scored.results, [("nonsense", 0.5, 1.0, 1.0)])  # type: ignore[method-assign]
        failing = EvaluationRunService(UnitOfWorkService(create_session_factory(owner_url)), EvaluationWriteDatabaseRepository, audit, scoring=broken)
        with pytest.raises(Exception):  # noqa: B017
            run(failing.run("ops", a, "ABC set 2", "m1", trials))
        assert len(run(_read(a, datetime.now(UTC), datetime.now(UTC)))[0]) == before
