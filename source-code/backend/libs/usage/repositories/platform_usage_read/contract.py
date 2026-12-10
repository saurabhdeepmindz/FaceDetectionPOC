"""
@file     libs/usage/repositories/platform_usage_read/contract.py
@module   Platform usage
@description
  PlatformUsageReadRepository (contract).
  In plain words: what the platform usage report reads across tenants: the tenant list and the monthly sums.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT03-003, US-PLT03-004
@subtask  ST-PLT03-003-BE-01
@contract C-PLT03-01, C-PLT03-02
@owasp   A01 A03 AC-SEC-PLT-07-01
"""
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class TenantEntry:
    """One tenant of the platform list: its id, name, short code and state."""

    tenant_id: uuid.UUID
    name: str
    code: str
    status: str


@dataclass(frozen=True)
class MonthSums:
    """The sums of a period for one tenant."""

    checks: int = 0
    matched: int = 0
    not_matched: int = 0
    refused: int = 0
    spoof: int = 0
    photos: int = 0


@dataclass(frozen=True)
class OverviewRow:
    """One tenant for the platform overview: its state, the checks of the month and its monthly allowance (None when it has none)."""

    tenant_id: uuid.UUID
    name: str
    code: str
    status: str
    checks: int
    allowance: int | None


class PlatformUsageReadRepository(ABC):
    """
    @class PlatformUsageReadRepository
    @story US-PLT03-003
    @subtask ST-PLT03-003-BE-01
    In plain words: read-only and platform-wide; the caller must be on the platform role.
    @dependencies none
    Class RTM: US-PLT03-003 | ST-PLT03-003-BE-01 | C-PLT03-01 | A01
    """

    @abstractmethod
    async def tenants(self) -> list[TenantEntry]:
        """Every tenant on the platform, by name."""

    @abstractmethod
    async def sums(self, first_month: date, last_month: date) -> dict[uuid.UUID, MonthSums]:
        """The sums of the monthly rows from `first_month` to `last_month` (first days of months, both included), for each tenant that has rows."""

    @abstractmethod
    async def overview_rows(self, month: date) -> list[OverviewRow]:
        """Every tenant with the checks counted in `month` and its monthly allowance."""
