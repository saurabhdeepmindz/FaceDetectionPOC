"""
@file     libs/tenants/repositories/tenant/contract.py
@module   Tenant administration
@description
  TenantRepository (contract).
  In plain words: the reads and writes of the tenant table; bound parameters only.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/repositories/tenant/contract.py
@lld-synced v0.1
@status   built
@story    US-PLT01-001
@subtask  ST-PLT01-001-BE-07
@contract C-PLT01-01
"""
import uuid
from abc import ABC, abstractmethod

from libs.tenants.models.tenant_model import TenantModel


class TenantRepository(ABC):
    """
    @class TenantRepository
    @story US-PLT01-001
    @subtask ST-PLT01-001-BE-07
    @contract C-PLT01-01
    @owasp A03 AC-SEC-PLT-05-03
    @owasp A04 AC-SEC-PLT-05-04
    In plain words: hostile text stays a bound value and never changes a query; a short code is unique without letter case, so two creates at once leave one tenant.
    @dependencies TenantModel
    Class RTM: US-PLT01-001 | ST-PLT01-001-BE-07 | C-PLT01-01 | A03 AC-SEC-PLT-05-03; A04 AC-SEC-PLT-05-04
    """

    @abstractmethod
    async def list_page(self, search: str | None, status: str | None, offset: int, limit: int) -> tuple[list[TenantModel], int]:
        """One page of tenants (name or short code contains `search`, optional status) and the count of all matches."""

    @abstractmethod
    async def get_by_id(self, tenant_id: uuid.UUID) -> TenantModel | None:
        """Find a tenant by id."""

    @abstractmethod
    async def get_by_short_code_ci(self, short_code: str) -> TenantModel | None:
        """Find a tenant by short code, letter case ignored, offboarded ones included."""

    @abstractmethod
    async def insert(self, tenant: TenantModel) -> TenantModel:
        """Adds one tenant; a short code that is already taken (any case) raises ConflictException."""

    @abstractmethod
    async def set_keep_months(self, tenant_id: uuid.UUID, months: int) -> bool:
        """Writes the keep period; for a tenant already offboarded the keep date moves with it. False when the tenant is unknown."""

    @abstractmethod
    async def update_status(self, tenant_id: uuid.UUID, current: str, target: str, keep_months: int = 12) -> bool:
        """Changes the status only if it still is `current` (one write); False means somebody else changed it first. Going to offboarded also writes the time and the date until which the data is kept (`keep_months` later)."""

    @abstractmethod
    async def hard_delete(self, tenant_id: uuid.UUID) -> int:
        """Permanently deletes the tenant and every child record belonging to it (keeping the immutable audit log); returns deleted row count, or -1 if unknown."""
