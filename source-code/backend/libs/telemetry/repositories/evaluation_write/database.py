"""
@file     libs/telemetry/repositories/evaluation_write/database.py
@module   Accuracy and speed dashboard
@description
  The write of one evaluation run into the three evaluation tables.
  In plain words: three inserts in the caller's transaction, so a failure part way leaves no partial run.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-006
@subtask  ST-TEN10-006-IN-08
@contract C-TEN10-02
@owasp   A04 A08 A09 AC-SEC-TEN-17-11 AC-SEC-TEN-17-12 AC-SEC-TEN-17-13
"""
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.telemetry.repositories.evaluation_write.contract import EvaluationWriteRepository, RunToStore

RUN = text(
    "INSERT INTO evaluation_runs (tenant_id, kind, run_date, dataset_label, genuine_trials, impostor_trials, attack_trials, bona_fide_trials, model_version, result_digest) "
    "VALUES (:t, 'accuracy', :d, :label, :g, :i, :a, :b, :model, :digest) RETURNING id"
)
RESULT = text("INSERT INTO evaluation_results (run_id, metric, tenant_id, value) VALUES (:r, :m, :t, :v)")
POINT = text("INSERT INTO evaluation_points (run_id, curve, x, tenant_id, a, b) VALUES (:r, :c, :x, :t, :a, :b)")


class EvaluationWriteDatabaseRepository(EvaluationWriteRepository):
    """
    @class EvaluationWriteDatabaseRepository
    @story US-TEN10-006
    @subtask ST-TEN10-006-IN-08
    In plain words: inserts one run; the session must belong to the owner role (the application roles may only read these tables).
    @dependencies AsyncSession
    Class RTM: US-TEN10-006 | ST-TEN10-006-IN-08 | C-TEN10-02 | A08
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def store_run(self, run: RunToStore) -> int:
        tenant = str(run.tenant_id)
        run_id = (await self._session.execute(RUN, {"t": tenant, "d": run.run_date, "label": run.dataset_label, "g": run.genuine_trials, "i": run.impostor_trials,
                                                    "a": run.attack_trials, "b": run.bona_fide_trials, "model": run.model_version, "digest": run.digest})).scalar_one()
        for metric, value in run.results.items():
            await self._session.execute(RESULT, {"r": run_id, "m": metric, "t": tenant, "v": value})
        for curve, x, a, b in run.points:
            await self._session.execute(POINT, {"r": run_id, "c": curve, "x": x, "t": tenant, "a": a, "b": b})
        return int(run_id)
