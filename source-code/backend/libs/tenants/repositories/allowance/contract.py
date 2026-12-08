"""
@file     libs/tenants/repositories/allowance/contract.py
@module   Tenant limits
@description
  AllowanceRepository (contract).
  In plain words: what the allowance job and the allowance view read and write: checks used, tenants that may need a warning, and the warning flag.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-008
@subtask  ST-PLT02-008-BE-02
"""
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class DueTenant:
    """An active tenant that has used checks this month and has no warning yet: its checks used and its allowance."""

    tenant_id: uuid.UUID
    used: int
    allowance: int


class AllowanceRepository(ABC):
    """
    @class AllowanceRepository
    @story US-PLT02-008
    @subtask ST-PLT02-008-BE-02
    In plain words: `candidates` lists active tenants with usage and no warning for the month; `raise_flag` writes the flag once; `used` and `is_raised` answer for one tenant.
    @dependencies none
    Class RTM: US-PLT02-008 | ST-PLT02-008-BE-02 | no contract
    """

    @abstractmethod
    async def candidates(self, month: date) -> list[DueTenant]:
        """Active tenants with a usage row for the month and no warning flag yet."""

    @abstractmethod
    async def raise_flag(self, tenant_id: uuid.UUID, month: date) -> bool:
        """Writes the flag; False when it was already there (never a second warning in a month)."""

    @abstractmethod
    async def used(self, tenant_id: uuid.UUID, month: date) -> int:
        """Checks counted for the tenant in the month."""

    @abstractmethod
    async def is_raised(self, tenant_id: uuid.UUID, month: date) -> bool:
        """Whether the month's warning has been raised."""
