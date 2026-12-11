"""
@file     libs/telemetry/repositories/platform_dashboard_read/contract.py
@module   Platform dashboard
@description
  The promise of the platform dashboard read: counts, response times and a per-tenant table over the check logs of all tenants, as numbers only.
  In plain words: the platform owner sees how checks end across every tenant (or one tenant) without any person, name, photo or face data.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-020, US-PLT03-021
@subtask  ST-PLT03-020-BE-01
@contract C-PLT03-20
@owasp   A01 A04 AC-SEC-PLT-02-01
"""
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime

from libs.telemetry.repositories.dashboard_read.contract import Series

ROAMING_REASONS = ("ROAMING_TOO_FAR", "FACE_OFF_CENTER", "HEAD_TURNED_AWAY", "HEAD_TILTED_AWAY", "HEAD_TILTED_ROLL")


@dataclass(frozen=True)
class PlatformWindow:
    """A time window (start included, end excluded) and an optional tenant."""

    start: datetime
    end: datetime
    tenant: uuid.UUID | None = None


@dataclass(frozen=True)
class PlatformFigures:
    """Verify and identify calls by outcome; `roaming` is a refusal for where the face stands, `spoof` a refusal as a fake, `refused` any other refusal."""

    matched: int = 0
    not_matched: int = 0
    refused: int = 0
    roaming: int = 0
    spoof: int = 0
    p95_ms: float | None = None
    avg_ms: float | None = None
    tenants_with_checks: int = 0


@dataclass(frozen=True)
class TenantFigures:
    """One tenant's row of the table: counts only."""

    tenant_id: uuid.UUID
    name: str
    code: str
    checks: int = 0
    refused: int = 0
    roaming: int = 0
    spoof: int = 0
    p95_ms: float | None = None


@dataclass(frozen=True)
class TenantChoice:
    tenant_id: uuid.UUID
    name: str
    code: str


@dataclass(frozen=True)
class PlatformExtras:
    """Refusals by reason code, most frequent first."""

    reasons: list[tuple[str, int]] = field(default_factory=list)


class PlatformDashboardReadRepository(ABC):
    """
    @class PlatformDashboardReadRepository
    @story US-PLT03-020, US-PLT03-021
    @subtask ST-PLT03-020-BE-02
    In plain words: read-only; the platform role reads across tenants; test calls are never counted; nothing returned names a person.
    @dependencies none
    Class RTM: US-PLT03-020 | ST-PLT03-020-BE-02 | C-PLT03-20 | A01 A04
    """

    @abstractmethod
    async def figures(self, window: PlatformWindow) -> PlatformFigures:
        """Counts of verify and identify calls by outcome, and the average and 95th percentile of the total time."""

    @abstractmethod
    async def series(self, window: PlatformWindow, step: str) -> Series:
        """Checks and response times for each hour or day (IST); periods with no check are left out."""

    @abstractmethod
    async def reasons(self, window: PlatformWindow, limit: int) -> PlatformExtras:
        """The refusal reason codes, most frequent first."""

    @abstractmethod
    async def tenant_rows(self, window: PlatformWindow, limit: int) -> list[TenantFigures]:
        """The tenants with the most checks in the window (verify and identify), most first."""

    @abstractmethod
    async def tenants(self) -> list[TenantChoice]:
        """Every tenant, for the filter list."""
