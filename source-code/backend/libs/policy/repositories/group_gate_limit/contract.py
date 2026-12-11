"""
@file     libs/policy/repositories/group_gate_limit/contract.py
@module   Match policy
@description
  What the store of group gate limits offers.
  In plain words: read all of a tenant's groups, set one group, remove one group; every call is for one tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R122)
@lld-synced v0.1
@status   built
@story    US-API04-003, US-API04-004
@subtask  ST-API04-003-BE-10
@contract C-API04-03, C-API04-04
@owasp    A01 A03 A04 A09
"""
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class StoredGroupLimits:
    """The limits of one group with who saved them and when."""

    group_id: str
    limits: dict[str, float]
    updated_by: str
    updated_at: datetime


class GroupGateLimitRepository(ABC):
    """
    @class GroupGateLimitRepository
    @story US-API04-003
    @subtask ST-API04-003-BE-10
    In plain words: the tenant is in every call (row-level security is the second lock).
    @dependencies none
    Class RTM: US-API04-003 | ST-API04-003-BE-10 | C-API04-03 | A01
    """

    @abstractmethod
    async def all_for(self, tenant_id: uuid.UUID) -> list[StoredGroupLimits]:
        """Every group of the tenant that has set limits."""

    @abstractmethod
    async def put(self, tenant_id: uuid.UUID, group_id: str, limits: dict[str, float], updated_by: str) -> None:
        """Replace the group's row (insert the first time)."""

    @abstractmethod
    async def delete(self, tenant_id: uuid.UUID, group_id: str) -> int:
        """Remove the group's row; the number removed."""
