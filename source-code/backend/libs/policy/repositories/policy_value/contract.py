"""
@file     libs/policy/repositories/policy_value/contract.py
@module   Match policy
@description
  The promise of the policy store: read a tenant's values and replace them.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-001, US-TEN06-002, US-TEN06-003, US-TEN06-004
@subtask  ST-TEN06-001-BE-01
@contract C-TEN06-01, C-TEN06-02, C-TEN06-04
@owasp   A01 A03 A04 A09 AC-SEC-TEN-13-01
"""
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime

from libs.policy.models.policy_values_model import PolicyValues


@dataclass(frozen=True)
class StoredPolicy:
    """The saved values with who saved them and when."""

    values: PolicyValues
    updated_by: str
    updated_at: datetime


class PolicyValueRepository(ABC):
    """
    @class PolicyValueRepository
    @story US-TEN06-001
    @subtask ST-TEN06-001-BE-03
    In plain words: every call is for one tenant (row-level security is the second lock).
    @dependencies none
    Class RTM: US-TEN06-001 | ST-TEN06-001-BE-03 | C-TEN06-01 | A01
    """

    @abstractmethod
    async def get(self, tenant_id: uuid.UUID) -> StoredPolicy | None:
        """The saved row, or None when the tenant never saved."""

    @abstractmethod
    async def put(self, tenant_id: uuid.UUID, values: PolicyValues, updated_by: str) -> None:
        """Replace the row (insert the first time)."""
