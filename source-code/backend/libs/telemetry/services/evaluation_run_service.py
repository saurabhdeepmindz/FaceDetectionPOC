"""
@file     libs/telemetry/services/evaluation_run_service.py
@module   Accuracy and speed dashboard
@description
  EvaluationRunService: scores a set of labelled scores and stores the run as counts only.
  In plain words: it writes an audit entry when a run starts (who, when, data set, model version), scores the trials, stores the run, its results and its points
  in one transaction (a failure leaves no partial run) and writes a second entry with the run id. It never receives or keeps a picture or a template.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-006
@subtask  ST-TEN10-006-IN-01
@contract C-TEN10-02
@owasp   A04 A08 A09 AC-SEC-TEN-17-11 AC-SEC-TEN-17-12 AC-SEC-TEN-17-13
"""
import uuid
from collections.abc import Awaitable, Callable
from datetime import date
from typing import Any

from libs.common import ClockService, TenantScope
from libs.database import UnitOfWorkService
from libs.telemetry.repositories.evaluation_write import RunToStore
from libs.telemetry.services.evaluation_scoring_service import EvaluationScoringService, Trial

Audit = Callable[[str, uuid.UUID, str, dict[str, Any]], Awaitable[None]]


class EvaluationRunService:
    """
    @class EvaluationRunService
    @story US-TEN10-006
    @subtask ST-TEN10-006-IN-01
    In plain words: only this command writes an evaluation run; it is not reachable through the console or the API.
    @dependencies UnitOfWorkService, EvaluationWriteRepository, EvaluationScoringService, audit callback
    Class RTM: US-TEN10-006 | ST-TEN10-006-IN-01 | C-TEN10-02 | A04 A08 A09
    """

    def __init__(self, unit: UnitOfWorkService, write: Callable[[Any], Any], audit: Audit, clock: ClockService | None = None,
                 scoring: EvaluationScoringService | None = None) -> None:
        self._unit, self._write, self._audit = unit, write, audit
        self._clock = clock or ClockService()
        self._scoring = scoring or EvaluationScoringService()

    async def run(self, operator: str, tenant: uuid.UUID, label: str, model_version: str, trials: list[Trial], threshold: float = 0.5, liveness_threshold: float = 0.5) -> int:
        label, model_version = label.strip(), model_version.strip()
        if not label or len(label) > 120 or not model_version or len(model_version) > 80:
            raise ValueError("The data set label (up to 120 characters) and the model version (up to 80) are required.")
        scored = self._scoring.score(trials, threshold, liveness_threshold)
        await self._audit(operator, tenant, "evaluation_run_started", {"dataset": label, "model_version": model_version, "trials": sum(scored.counts.values())})
        digest = self._scoring.digest(label, model_version, scored.counts, scored.results, scored.points)
        stored: list[int] = []

        async def act(session: Any) -> None:
            stored.append(await self._write(session).store_run(RunToStore(
                tenant, self._today(), label, model_version, scored.counts["genuine"], scored.counts["impostor"], scored.counts["attack"], scored.counts["bona_fide"],
                scored.results, scored.points, digest)))

        await self._unit.run(TenantScope.for_tenant(str(tenant), operator), [act])
        await self._audit(operator, tenant, "evaluation_run_stored", {"run_id": stored[0], "dataset": label, "model_version": model_version})
        return stored[0]

    def _today(self) -> date:
        return self._clock.now_utc().date()
