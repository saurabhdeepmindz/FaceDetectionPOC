"""
@file     libs/telemetry/repositories/dashboard_read/contract.py
@module   Tenant dashboard
@description
  The promise of the dashboard read: counts, reasons, response times and the list of gates of one tenant, read from the check log.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN01-003, US-TEN01-004, US-TEN01-005, US-TEN01-007
@subtask  ST-TEN01-003-BE-01
@contract C-TEN01-03, C-TEN01-04, C-TEN01-05
@owasp   A01 A03 A04 A09 AC-SEC-TEN-03-01
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class Figures:
    """What the tiles and the outcome mix need for a window: verify and identify calls only."""

    matched: int = 0
    not_matched: int = 0
    refused: int = 0
    spoof: int = 0
    p95_ms: float | None = None
    avg_ms: float | None = None
    roaming: int = 0  # R127: refusals for where the face stood; they are also part of `refused`


@dataclass(frozen=True)
class Point:
    """One hour or day of a series."""

    at: datetime
    checks: int = 0
    avg_ms: float | None = None
    p95_ms: float | None = None


@dataclass(frozen=True)
class Gate:
    """A group (gate) of the tenant."""

    gate_id: str
    name: str


@dataclass(frozen=True)
class Window:
    """A time window (start included, end excluded) and an optional gate."""

    start: datetime
    end: datetime
    gate: str | None = None


@dataclass(frozen=True)
class ReasonCount:
    reason: str
    count: int = 0


@dataclass(frozen=True)
class Extras:
    """The three extra panels: spoof refusals by reason, the busiest minute (IST) and the calls that ended in a server error."""

    spoof_reasons: list[ReasonCount] = field(default_factory=list)
    busiest_at: datetime | None = None
    busiest_checks: int = 0
    server_errors: int = 0


@dataclass(frozen=True)
class Series:
    step: str
    points: list[Point] = field(default_factory=list)


class DashboardReadRepository(ABC):
    """
    @class DashboardReadRepository
    @story US-TEN01-003, US-TEN01-004
    @subtask ST-TEN01-003-BE-02
    In plain words: read-only; every call is for the session's tenant (row-level security is the second lock); test calls are never counted.
    @dependencies none
    Class RTM: US-TEN01-003 | ST-TEN01-003-BE-02 | C-TEN01-03 | A01
    """

    @abstractmethod
    async def figures(self, window: Window) -> Figures:
        """Counts of verify and identify calls by outcome, spoof refusals, and the average and 95th percentile of the total time."""

    @abstractmethod
    async def reasons(self, window: Window, limit: int) -> list[ReasonCount]:
        """The refusal reasons of verify and identify calls, most frequent first."""

    @abstractmethod
    async def extras(self, window: Window) -> Extras:
        """Spoof refusals by reason, the minute (IST) with most verify and identify calls, and the count of server errors."""

    @abstractmethod
    async def series(self, window: Window, step: str) -> Series:
        """Checks and response times for each hour or day (IST) of the window; hours and days with no check are left out."""

    @abstractmethod
    async def gates(self) -> list[Gate]:
        """The active groups of the tenant."""

    async def enrolled(self) -> int:
        """R127: the number of active people (enrolled profiles) of the tenant."""
        return 0

    @abstractmethod
    async def has_data(self) -> bool:
        """Whether the tenant has any counted call at all."""
