"""
@file     libs/tenants/repositories/tenant_limits/contract.py
@module   Tenant administration
@description
  TenantLimitsRepository (contract).
  In plain words: writes the starting limits of a new tenant.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/repositories/tenant_limits/contract.py
@lld-synced v0.1
@status   built
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-05
@contract C-PLT01-02
"""
import uuid
from abc import ABC, abstractmethod

from libs.tenants.models.tenant_limits_model import TenantLimitsModel


class TenantLimitsRepository(ABC):
    """
    @class TenantLimitsRepository
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-05
    @contract C-PLT01-02
    In plain words: `create` adds the one row of a tenant; a second row for the same tenant is refused. EPIC-PLT-02 extends this contract.
    @dependencies TenantLimitsModel
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-05 | C-PLT01-02
    """

    @abstractmethod
    async def create(self, limits: TenantLimitsModel) -> TenantLimitsModel:
        """Adds the limits of one tenant; a tenant that already has limits raises ConflictException."""

    @abstractmethod
    async def get(self, tenant_id: uuid.UUID) -> TenantLimitsModel | None:
        """The limits of one tenant, or None."""

    @abstractmethod
    async def update(self, tenant_id: uuid.UUID, requests_per_minute: int, monthly_allowance: int) -> bool:
        """Sets both limits in one write; False when the tenant has no limits row."""
