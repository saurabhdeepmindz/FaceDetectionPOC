"""
@file     libs/bulk_upload/services/bulk_enrol_worker_service.py
@module   Bulk upload
@description
  The worker of the bulk upload: takes the next pending row, runs its photo through the enrolment pipeline, writes the result and drops the photo.
  In plain words: one row is one step; a refused or failing photo is that row's result and the job goes on; with no pipeline installed it takes nothing and the job stays queued.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-004
@subtask  ST-TEN03-003-BE-03
@contract C-TEN03-03
@owasp   A01 A03 A04 AC-SEC-TEN-10-02
"""
import asyncio
import contextlib
import logging
import uuid
from collections.abc import Callable
from typing import Any

from libs.audit import AuditAction
from libs.bulk_upload.repositories.upload_job.contract import PendingRow, UploadJobRepository
from libs.common import BaseApiException, TenantScope
from libs.employees import ConsoleEnrolCommand

LOG = logging.getLogger("fdapi.bulk_upload")
FAILED_HINT = "This photo could not be processed. Try it again later."


class BulkEnrolWorker:
    """
    @class BulkEnrolWorker
    @story US-TEN03-004
    @subtask ST-TEN03-003-BE-04
    @contract C-TEN03-04
    @owasp A04 A08 AC-SEC-TEN-10-02
    In plain words: `run_once` handles one row and says whether it did; `run_forever` loops until told to stop. The photo is unsealed in memory only, passed to the pipeline and dropped; nothing of it is logged.
    @dependencies UnitOfWorkService, UploadJobRepository, the enrolment pipeline, the secret cipher, audit writer
    Class RTM: US-TEN03-004 | ST-TEN03-003-BE-04 | C-TEN03-04 | A04 A08 AC-SEC-TEN-10-02
    """

    def __init__(self, unit: Any, bound: Callable[[Any], UploadJobRepository], finder: Any, pipeline_of: Callable[[], Any], cipher: Any, audit: Any) -> None:
        self._unit, self._bound, self._finder, self._pipeline_of, self._cipher, self._audit = unit, bound, finder, pipeline_of, cipher, audit

    async def run_once(self) -> bool:
        pipeline = self._pipeline_of()
        if pipeline is None:
            return False
        found = await self._finder.next_pending()
        if found is None:
            return False
        tenant, job = found
        scope = TenantScope.for_tenant(str(tenant), "bulk-worker")
        loaded: list[PendingRow] = []

        async def load(session: Any) -> None:
            loaded.extend(await self._bound(session).pending(tenant, job, 1))

        await self._unit.run(scope, [load])
        if not loaded:
            return False
        row = loaded[0]
        result, code, hint = await self._process(pipeline, tenant, job, row)
        state: dict[str, Any] = {}

        async def finish(session: Any) -> None:
            repo = self._bound(session)
            await repo.finish_row(tenant, job, row.row_no, result, code, hint)
            state["view"] = await repo.get(tenant, job)

        await self._unit.run(scope, [finish])
        view = state["view"]
        if view is not None and view.state == "done":
            await self._audit.record(actor="bulk-worker", action=AuditAction.ADMIN_ACTION, target=str(job), result="success", tenant_id=tenant,
                                     details={"event": "bulk_upload_finished", "total": view.total, "accepted": view.accepted, "refused": view.refused})
        return True

    async def _process(self, pipeline: Any, tenant: uuid.UUID, job: uuid.UUID, row: PendingRow) -> tuple[str, str | None, str | None]:
        try:
            photo = self._cipher.decrypt(row.sealed, f"{job}:{row.row_no}")
            await pipeline.enroll(ConsoleEnrolCommand(str(tenant), f"job-{job.hex[:12]}", row.employee_id, row.name, row.group_id, (photo,), None, None, {}, None))
        except BaseApiException as refusal:
            return "refused", str(refusal.code)[:64], (str(getattr(refusal, "hint", None) or refusal.message))[:200]
        except Exception:  # one photo failing never stops the job; nothing of the photo is logged
            LOG.warning("bulk upload row failed: job %s row %s", job, row.row_no)
            return "refused", "PROCESSING_FAILED", FAILED_HINT
        return "accepted", None, None

    async def run_forever(self, stop: asyncio.Event, idle_seconds: float = 2.0) -> None:
        while not stop.is_set():
            try:
                worked = await self.run_once()
            except Exception:
                LOG.warning("bulk upload worker step failed")
                worked = False
            if not worked:
                with contextlib.suppress(asyncio.TimeoutError):
                    await asyncio.wait_for(stop.wait(), idle_seconds)
