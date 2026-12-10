"""
@file     libs/tenants/repositories/tenant_purge/fakes.py
@module   Tenant lifecycle
@description
  A memory form of the tenant purge repository for tests.
  In plain words: keeps tenants in a dict and refuses a tenant that is not due, like the database function.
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
from datetime import datetime

from libs.tenants.repositories.tenant_purge.contract import TenantPurgeRepository


class MemoryTenantPurgeRepository(TenantPurgeRepository):
    """
    @class MemoryTenantPurgeRepository
    @story US-PLT01-015
    @subtask ST-PLT01-015-BE-02
    In plain words: `tenants` maps an id to a dict with status, keep_until (or None), purged and rows; `purge` raises ValueError for a tenant that is not due.
    @dependencies TenantPurgeRepository
    Class RTM: US-PLT01-015 | ST-PLT01-015-BE-02 | C-PLT01-15 | no owasp
    """

    def __init__(self) -> None:
        self.tenants: dict[uuid.UUID, dict] = {}
        self.now: datetime | None = None

    def _is_due(self, t: dict, now: datetime) -> bool:
        return t["status"] == "offboarded" and t["keep_until"] is not None and t["keep_until"] <= now and not t["purged"]

    async def due(self, now: datetime) -> list[uuid.UUID]:
        self.now = now
        return [k for k, t in self.tenants.items() if self._is_due(t, now)]

    async def purge(self, tenant_id: uuid.UUID) -> int:
        t = self.tenants.get(tenant_id)
        if t is None or self.now is None or not self._is_due(t, self.now):
            raise ValueError("tenant is not due for purge")
        t["purged"] = True
        rows, t["rows"] = t["rows"], 0
        return rows
