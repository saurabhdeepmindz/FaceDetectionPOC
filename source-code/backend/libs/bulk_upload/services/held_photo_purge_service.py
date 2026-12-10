"""
@file     libs/bulk_upload/services/held_photo_purge_service.py
@module   Bulk upload
@description
  HeldPhotoPurgeService: removes the photos of a bulk upload that was never finished, once the job is older than the limit.
  In plain words: a bulk upload keeps each photo sealed until its row is processed; if the worker never gets to a row (for example it was down), the photo would stay for ever, so after the limit (7 days unless the setting HELD_PHOTO_DAYS says otherwise) every waiting row of such a job is refused with the reason UPLOAD_EXPIRED, its photo is deleted and the job is closed; the report then tells the Administrator to upload that person again.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API07-006
@subtask  ST-API07-006-BE-01
@contract C-API07-06
@owasp   A02 A04 A09
"""
import asyncio
import contextlib
import logging
from datetime import timedelta
from typing import Any

from libs.audit import AuditAction
from libs.common import ClockService, TenantScope

LOG = logging.getLogger(__name__)
HELD_PHOTO_DAYS = 7
REASON_CODE = "UPLOAD_EXPIRED"
HINT = "The upload was not processed within {days} days and the photo was removed. Upload this person again."


class HeldPhotoPurgeService:
    """
    @class HeldPhotoPurgeService
    @story US-API07-006
    @subtask ST-API07-006-BE-01
    @contract C-API07-06
    @owasp A02 A04 A09
    In plain words: `run` is one pass and returns how many photos it removed; `run_forever` repeats it every hour until told to stop. Each job is closed in its own tenant's session and noted in the audit trail (counts only, no name, no photo).
    @dependencies UnitOfWorkService, UploadJobRepository, SessionAuditWriter, ClockService
    Class RTM: US-API07-006 | ST-API07-006-BE-01 | C-API07-06 | A02 A04 A09
    """

    def __init__(self, unit: Any, bound: Any, finder: Any, audit: Any, clock: ClockService | None = None, days: int = HELD_PHOTO_DAYS) -> None:
        if days < 1:
            raise ValueError("the limit is at least one day")
        self._unit, self._bound, self._finder, self._audit = unit, bound, finder, audit
        self._clock, self._days = clock or ClockService(), days
        self._hint = HINT.format(days=days)

    async def run(self) -> int:
        cutoff = self._clock.now_utc() - timedelta(days=self._days)
        removed = 0
        for tenant, job in await self._finder.stale_jobs(cutoff):
            count: list[int] = []

            async def close(session: Any, tenant=tenant, job=job, count=count) -> None:
                count.append(await self._bound(session).expire_job(tenant, job, REASON_CODE, self._hint))

            await self._unit.run(TenantScope.for_tenant(str(tenant), "photo-purge"), [close])
            removed += count[0]
            await self._audit.record(actor="photo-purge", action=AuditAction.ADMIN_ACTION, target=str(job), result="success", tenant_id=tenant,
                                     details={"event": "held_photos_purged", "rows": count[0], "older_than_days": self._days})
        return removed

    async def run_forever(self, stop: asyncio.Event, idle_seconds: float = 3600.0) -> None:
        while not stop.is_set():
            try:
                await self.run()
            except Exception:  # noqa: BLE001 - one failed pass must not end the job
                LOG.warning("held photo purge pass failed")
            with contextlib.suppress(asyncio.TimeoutError):
                await asyncio.wait_for(stop.wait(), idle_seconds)
