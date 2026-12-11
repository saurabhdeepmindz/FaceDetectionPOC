"""
@file     libs/telemetry/services/report_worker_service.py
@module   Reports
@description
  The worker that builds queued reports, makes the jobs of due schedules and expires old reports.
  In plain words: run_once does one thing per pass: make the jobs of schedules that are due, then build one queued report, then (at most once a minute) empty the reports older than their keep time; run_forever repeats until stopped.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.2.md
@pseudo-source none (R120)
@lld-synced v0.2
@status   built
@story    US-API06-013
@subtask  ST-API06-013-BE-03
@owasp    A01 A02 A03 A04 A09
"""
import asyncio
import contextlib
import logging
import uuid
from collections.abc import Callable
from datetime import timedelta
from typing import Any

from libs.common import BaseApiException, ClockService, Principal, RoleCode, TenantScope
from libs.telemetry.services.report_job_service import KEEP_DAYS, next_run
from libs.telemetry.services.report_service import IST

LOG = logging.getLogger(__name__)
MAX_CONTENT = 1_000_000  # characters; a report that is bigger fails instead of filling the table
DUE_PER_PASS = 20
SWEEP_SECONDS = 60


class ReportWorkerService:
    """
    @class ReportWorkerService
    @story US-API06-013
    @subtask ST-API06-013-BE-05
    @owasp A01 A04 A09 AC-SEC-API-06-05
    In plain words: it acts for the tenant Administrator who asked (or for the schedule): the same report builder, the same tenant scope, no photo or template. A report that fails is marked failed with a short code and never retried by itself.
    @dependencies UnitOfWorkService, ReportJobRepository, ReportService, audit
    Class RTM: US-API06-013 | ST-API06-013-BE-05 | C-API06-02 | A01 A04 A09
    """

    def __init__(self, unit: Any, bound: Callable[[Any], Any], finder: Any, reports: Any, audit: Any, clock: ClockService | None = None) -> None:
        self._unit, self._bound, self._finder, self._reports, self._audit = unit, bound, finder, reports, audit
        self._clock = clock or ClockService()
        self._swept = None

    async def _make_scheduled_jobs(self) -> bool:
        now, did = self._clock.now_utc(), False
        for s in await self._finder.due_schedules(now, DUE_PER_PASS):
            today = now.astimezone(IST).date()
            last = today - timedelta(days=1)
            job_id = uuid.uuid4()

            async def act(session: Any, s=s, last=last, job_id=job_id) -> None:
                repo = self._bound(session)
                await repo.create_job(s.tenant_id, job_id, f"schedule:{s.id}", s.kind, last - timedelta(days=s.days - 1), last, s.gate, s.id)
                await repo.advance_schedule(s.tenant_id, s.id, next_run(now, s.every, s.next_run_at), job_id)

            await self._unit.run(TenantScope.for_tenant(str(s.tenant_id), "report-schedule"), [act])
            did = True
        return did

    async def _build_one(self) -> bool:
        found = await self._finder.next_queued()
        if found is None:
            return False
        tenant, job_id = found
        scope = TenantScope.for_tenant(str(tenant), "report-worker")
        claimed: list[bool] = []
        view: list[Any] = []
        asked: list[str] = []

        async def take(session: Any) -> None:
            repo = self._bound(session)
            claimed.append(await repo.claim(tenant, job_id))
            if claimed[0]:
                view.append(await repo.get_job(tenant, job_id))
                asked.append(await repo.requested_by(tenant, job_id) or "report-worker")

        await self._unit.run(scope, [take])
        if not claimed[0] or not view or view[0] is None:
            return True  # another worker took it; that still counts as a pass with work around
        job = view[0]
        actor = Principal(kind="user", subject_id=asked[0], tenant_id=str(tenant), role=int(RoleCode.TENANT_ADMIN))
        query = {"type": job.kind, "from": job.first_day.isoformat(), "to": job.last_day.isoformat(), "gate": job.gate}
        outcome: dict[str, Any] = {}
        try:
            text, name = await self._reports.build(actor, query, rate_limited=False, event="report_job_built")
            if len(text) > MAX_CONTENT:
                outcome["failure"] = "REPORT_TOO_LARGE"
            else:
                outcome.update(text=text, name=name, rows=max(0, text.count("\r\n") - 2))
        except BaseApiException as refusal:
            outcome["failure"] = str(getattr(refusal, "code", "REPORT_FAILED"))[:64]
        except Exception:  # noqa: BLE001
            LOG.warning("report job failed")
            outcome["failure"] = "REPORT_FAILED"

        async def save(session: Any) -> None:
            repo = self._bound(session)
            if "failure" in outcome:
                await repo.fail(tenant, job_id, outcome["failure"])
            else:
                await repo.finish(tenant, job_id, outcome["name"], outcome["text"], outcome["rows"], self._clock.now_utc() + timedelta(days=KEEP_DAYS))

        await self._unit.run(scope, [save])
        return True

    async def _sweep(self) -> None:
        now = self._clock.now_utc()
        if self._swept is not None and (now - self._swept).total_seconds() < SWEEP_SECONDS:
            return
        self._swept = now
        await self._finder.expire_old(now)

    async def run_once(self) -> bool:
        worked = await self._make_scheduled_jobs()
        worked = await self._build_one() or worked
        await self._sweep()
        return worked

    async def run_forever(self, stop: asyncio.Event, idle_seconds: float = 3.0) -> None:
        while not stop.is_set():
            try:
                worked = await self.run_once()
            except Exception:
                LOG.warning("report worker step failed")
                worked = False
            if not worked:
                with contextlib.suppress(asyncio.TimeoutError):
                    await asyncio.wait_for(stop.wait(), idle_seconds)
