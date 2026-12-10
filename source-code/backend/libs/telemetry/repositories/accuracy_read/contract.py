"""
@file     libs/telemetry/repositories/accuracy_read/contract.py
@module   Accuracy and speed dashboard
@description
  The contract of the evaluation runs and the live speed figures behind the Accuracy and Speed Dashboard.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-10
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN10-001, US-TEN10-002, US-TEN10-003
@subtask  ST-TEN10-003-BE-02
@contract C-TEN10-01, C-TEN10-02, C-TEN10-03
@owasp   A01 A03 A04 AC-SEC-TEN-17-10
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date, datetime


@dataclass(frozen=True)
class Run:
    """One stored evaluation run: counts and labels only, never a picture or a template."""

    run_id: int
    kind: str
    run_date: date
    dataset_label: str
    genuine_trials: int
    impostor_trials: int
    attack_trials: int
    bona_fide_trials: int
    model_version: str


@dataclass(frozen=True)
class CurvePoint:
    """One point of a curve: `x` is the threshold or the live-person score, `a` and `b` the two error rates in percent."""

    curve: str
    x: float
    a: float
    b: float


@dataclass(frozen=True)
class Live:
    """The live figures of a period: calls timed, average and 95th percentile of the total time, calls that ended in a server error."""

    checks: int = 0
    errors: int = 0
    avg_ms: float | None = None
    p95_ms: float | None = None


@dataclass(frozen=True)
class StepTime:
    """The average time of one step of a check, in milliseconds."""

    step: str
    avg_ms: float


class AccuracyReadRepository(ABC):
    """
    @class AccuracyReadRepository
    @story US-TEN10-001, US-TEN10-002, US-TEN10-003
    @subtask ST-TEN10-003-BE-02
    In plain words: read-only; every call is for the session's tenant (row-level security is the second lock); there is no write here.
    @dependencies none
    Class RTM: US-TEN10-003 | ST-TEN10-003-BE-02 | C-TEN10-01
    """

    @abstractmethod
    async def runs(self, limit: int) -> list[Run]:
        """The tenant's runs, newest first, at most `limit`."""

    @abstractmethod
    async def results(self, run_id: int) -> dict[str, float]:
        """The stored figures of one run by name (far, frr, apcer, bpcer, throughput, errors ...)."""

    @abstractmethod
    async def points(self, run_id: int) -> list[CurvePoint]:
        """The curve points of one run, in order of `x` for each curve."""

    @abstractmethod
    async def live(self, start: datetime, end: datetime) -> Live:
        """Verify and identify calls in [start, end): how many, how many server errors, average and p95 of the total time."""

    @abstractmethod
    async def steps(self, start: datetime, end: datetime) -> list[StepTime]:
        """The average time of each step that the calls in [start, end) recorded, largest first is not promised."""
