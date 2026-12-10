"""
@file     libs/telemetry/repositories/evaluation_write/contract.py
@module   Accuracy and speed dashboard
@description
  The contract of the write of one evaluation run (the run, its results and its curve points, all or nothing).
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
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class RunToStore:
    """Counts, rates and curve points of one run; never a picture, a template or a name."""

    tenant_id: uuid.UUID
    run_date: date
    dataset_label: str
    model_version: str
    genuine_trials: int
    impostor_trials: int
    attack_trials: int
    bona_fide_trials: int
    results: dict[str, float]
    points: list[tuple[str, float, float, float]]  # curve, x, a, b
    digest: str


class EvaluationWriteRepository(ABC):
    """
    @class EvaluationWriteRepository
    @story US-TEN10-006
    @subtask ST-TEN10-006-IN-08
    In plain words: only the evaluation command writes the evaluation tables, with the owner role; the application roles can only read them.
    @dependencies none
    Class RTM: US-TEN10-006 | ST-TEN10-006-IN-08 | C-TEN10-02 | A08
    """

    @abstractmethod
    async def store_run(self, run: RunToStore) -> int:
        """Inserts the run, its results and its points in the caller's transaction and returns the run id."""
