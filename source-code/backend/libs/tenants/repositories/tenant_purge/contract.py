"""
@file     libs/tenants/repositories/tenant_purge/contract.py
@module   Tenant lifecycle
@description
  Contract of the tenant purge repository.
  In plain words: which offboarded tenants are due, and the one call that deletes a due tenant's records.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT01-015
@subtask  ST-PLT01-015-BE-02
@contract C-PLT01-15
@owasp   A01 A04
"""
import uuid
from abc import ABC, abstractmethod
from datetime import datetime


class TenantPurgeRepository(ABC):
    """
    @class TenantPurgeRepository
    @story US-PLT01-015
    @subtask ST-PLT01-015-BE-02
    @contract C-PLT01-15
    @owasp A01 A04
    In plain words: `due` lists offboarded tenants whose keep date has passed and that were not purged; `purge` asks the database to delete one of them and returns the number of rows removed (the database refuses a tenant that is not due).
    @dependencies none
    Class RTM: US-PLT01-015 | ST-PLT01-015-BE-02 | C-PLT01-15 | A01 A04
    """

    @abstractmethod
    async def due(self, now: datetime) -> list[uuid.UUID]:
        """Ids of tenants with status offboarded, a keep date at or before `now` and no purge yet."""

    @abstractmethod
    async def purge(self, tenant_id: uuid.UUID) -> int:
        """Deletes the records of the tenant (the tenant row, audit trail and deletion records stay) and stamps it purged; returns the rows deleted."""
