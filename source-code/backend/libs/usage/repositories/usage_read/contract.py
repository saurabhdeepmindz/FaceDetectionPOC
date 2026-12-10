"""
@file     libs/usage/repositories/usage_read/contract.py
@module   Tenant usage
@description
  UsageReadRepository (contract).
  In plain words: what the usage page reads for one tenant: the allowance, the month totals and the day rows.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-08
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN08-001
@subtask  ST-TEN08-001-BE-03
@contract C-TEN08-01
"""
import uuid
from abc import ABC, abstractmethod
from datetime import date


class UsageReadRepository(ABC):
    """
    @class UsageReadRepository
    @story US-TEN08-001
    @subtask ST-TEN08-001-BE-03
    In plain words: read-only; every call is for one tenant (row-level security is the second lock).
    @dependencies none
    Class RTM: US-TEN08-001 | ST-TEN08-001-BE-03 | no contract
    """

    @abstractmethod
    async def allowance(self, tenant_id: uuid.UUID) -> int | None:
        """The tenant's monthly allowance, or None when it has no limits row."""

    @abstractmethod
    async def month_totals(self, tenant_id: uuid.UUID, month: date) -> tuple[int, int] | None:
        """(checks, photos) of the month, or None when nothing was counted."""

    @abstractmethod
    async def days(self, tenant_id: uuid.UUID, start: date, end: date) -> dict[date, tuple[int, int]]:
        """(checks, photos) of each day from start to end that has a row."""
