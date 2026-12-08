"""
@file     libs/tenants/repositories/tenant_features/contract.py
@module   Tenant limits
@description
  TenantFeaturesRepository (contract).
  In plain words: reads and sets the capability switches of one tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-001, US-PLT02-003
@subtask  ST-PLT02-001-BE-06
"""
import uuid
from abc import ABC, abstractmethod


class TenantFeaturesRepository(ABC):
    """
    @class TenantFeaturesRepository
    @story US-PLT02-001, US-PLT02-003
    @subtask ST-PLT02-001-BE-06
    In plain words: `switches` gives every capability of the tenant as on or off (a missing row is off); `set_many` writes the ones given in one go.
    @dependencies none
    Class RTM: US-PLT02-001, US-PLT02-003 | ST-PLT02-001-BE-06 | no contract
    """

    @abstractmethod
    async def switches(self, tenant_id: uuid.UUID) -> dict[str, bool]:
        """Every Feature with its state; a capability with no row is False."""

    @abstractmethod
    async def set_many(self, tenant_id: uuid.UUID, switches: dict[str, bool]) -> None:
        """Sets the given capabilities (insert or update)."""
