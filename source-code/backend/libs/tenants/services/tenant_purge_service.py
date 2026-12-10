"""
@file     libs/tenants/services/tenant_purge_service.py
@module   Tenant lifecycle
@description
  TenantPurgeService: deletes the records of offboarded tenants whose keep period is over.
  In plain words: once an hour it finds the offboarded tenants whose keep date has passed and asks the database to delete each one's records; the tenant row, the audit trail and the deletion records stay; one failed tenant does not stop the others.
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
import asyncio
import contextlib
import logging
from typing import Any

from libs.audit import AuditAction
from libs.common import ClockService

LOG = logging.getLogger(__name__)


class TenantPurgeService:
    """
    @class TenantPurgeService
    @story US-PLT01-015
    @subtask ST-PLT01-015-BE-03
    @contract C-PLT01-15
    @owasp A01 A04 A09
    In plain words: `run` is one pass and returns how many tenants it purged; `run_forever` repeats it each hour until told to stop. Each purge is one database call that re-checks the tenant is due; the audit note holds the tenant and a row count, no name.
    @dependencies TenantPurgeRepository (called once for each step so each is its own transaction), SessionAuditWriter, ClockService
    Class RTM: US-PLT01-015 | ST-PLT01-015-BE-03 | C-PLT01-15 | A01 A04 A09
    """

    def __init__(self, repo: Any, audit: Any, clock: ClockService | None = None) -> None:
        self._repo, self._audit, self._clock = repo, audit, clock or ClockService()

    async def run(self) -> int:
        purged = 0
        for tenant in await self._repo.due(self._clock.now_utc()):
            try:
                rows = await self._repo.purge(tenant)
            except Exception:  # noqa: BLE001 - one tenant failing must not stop the others
                LOG.warning("tenant purge failed for one tenant")
                continue
            purged += 1
            try:
                await self._audit.record(actor="tenant-purge", action=AuditAction.ADMIN_ACTION, target=str(tenant), result="success", tenant_id=tenant,
                                         details={"event": "tenant_data_purged", "rows": rows})
            except Exception:  # noqa: BLE001 - the purge is done; a missing note is reported, not retried
                LOG.warning("tenant purge audit note failed for one tenant")
        return purged

    async def run_forever(self, stop: asyncio.Event, idle_seconds: float = 3600.0) -> None:
        while not stop.is_set():
            try:
                await self.run()
            except Exception:  # noqa: BLE001 - one failed pass must not end the job
                LOG.warning("tenant purge pass failed")
            with contextlib.suppress(asyncio.TimeoutError):
                await asyncio.wait_for(stop.wait(), idle_seconds)
