"""
@file     libs/telemetry/repositories/accuracy_read/database.py
@module   Accuracy and speed dashboard
@description
  PostgreSQL reads of the evaluation tables and the check log (bound parameters only).
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-001, US-TEN10-002, US-TEN10-003
@subtask  ST-TEN10-003-BE-03
@contract C-TEN10-01, C-TEN10-02, C-TEN10-03
@owasp   A01 A03 A04 AC-SEC-TEN-17-10
"""
from typing import Any

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.telemetry.repositories.accuracy_read.contract import (
    AccuracyReadRepository,
    CurvePoint,
    Live,
    Run,
    StepTime,
)

RUNS = text(
    "SELECT id, kind, run_date, dataset_label, genuine_trials, impostor_trials, attack_trials, bona_fide_trials, model_version "
    "FROM evaluation_runs ORDER BY run_date DESC, id DESC LIMIT :limit"
)
RESULTS = text("SELECT metric, value FROM evaluation_results WHERE run_id = :run")
POINTS = text("SELECT curve, x, a, b FROM evaluation_points WHERE run_id = :run ORDER BY curve, x")
LIVE = text(
    "SELECT count(*) FILTER (WHERE outcome <> 'error'), count(*) FILTER (WHERE outcome = 'error'), "
    "avg((timings_ms->>'total')::float) FILTER (WHERE outcome <> 'error'), "
    "percentile_cont(0.95) WITHIN GROUP (ORDER BY (timings_ms->>'total')::float) FILTER (WHERE outcome <> 'error') "
    "FROM check_log WHERE occurred_at >= :start AND occurred_at < :end AND is_test = false AND call IN ('verify', 'identify')"
)
STEPS = text(
    "SELECT t.key, avg(t.value::float) FROM check_log c, json_each_text(c.timings_ms) AS t "
    "WHERE c.occurred_at >= :start AND c.occurred_at < :end AND c.is_test = false AND c.call IN ('verify', 'identify') "
    "AND t.key IN ('capture', 'decode', 'detect', 'liveness', 'embed', 'search', 'record') GROUP BY t.key ORDER BY t.key"
)


def _num(v: Any) -> float | None:
    return None if v is None else round(float(v), 1)


class AccuracyReadDatabaseRepository(AccuracyReadRepository):
    """
    @class AccuracyReadDatabaseRepository
    @story US-TEN10-001, US-TEN10-002, US-TEN10-003
    @subtask ST-TEN10-003-BE-03
    In plain words: five reads; the evaluation tables are the tenant's own by row-level security and the application role cannot write them.
    @dependencies AsyncSession
    Class RTM: US-TEN10-003 | ST-TEN10-003-BE-03 | C-TEN10-01 | A01 A03
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def runs(self, limit: int) -> list[Run]:
        rows = (await self._session.execute(RUNS, {"limit": limit})).all()
        return [Run(int(r[0]), str(r[1]), r[2], str(r[3]), int(r[4]), int(r[5]), int(r[6]), int(r[7]), str(r[8])) for r in rows]

    async def results(self, run_id: int) -> dict[str, float]:
        return {str(r[0]): float(r[1]) for r in (await self._session.execute(RESULTS, {"run": run_id})).all()}

    async def points(self, run_id: int) -> list[CurvePoint]:
        return [CurvePoint(str(r[0]), float(r[1]), float(r[2]), float(r[3])) for r in (await self._session.execute(POINTS, {"run": run_id})).all()]

    async def live(self, start: Any, end: Any) -> Live:
        r = (await self._session.execute(LIVE, {"start": start, "end": end})).one()
        return Live(int(r[0] or 0), int(r[1] or 0), _num(r[2]), _num(r[3]))

    async def steps(self, start: Any, end: Any) -> list[StepTime]:
        return [StepTime(str(r[0]), round(float(r[1]), 1)) for r in (await self._session.execute(STEPS, {"start": start, "end": end})).all()]
