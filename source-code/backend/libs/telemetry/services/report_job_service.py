"""
@file     libs/telemetry/services/report_job_service.py
@module   Reports
@description
  The report jobs, their download links and their schedules, for the tenant Administrator.
  In plain words: a report can be asked for and fetched later: the job is queued and a worker builds the CSV; a finished job gives a short-lived signed link; a schedule makes a job daily, weekly or monthly for the last days. Only the tenant Administrator may ask; the tenant is the session's; at most 3 open jobs and 5 schedules.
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
import re
import uuid
from collections.abc import Callable
from datetime import date, datetime, time, timedelta
from typing import Any

from libs.common import KIND_USER, ClockService, ForbiddenException, InvalidRequestException, Principal, RoleCode, TenantScope
from libs.telemetry.errors.report_job_not_found_exception import ReportJobNotFoundException
from libs.telemetry.errors.too_many_report_jobs_exception import TooManyReportJobsException
from libs.telemetry.repositories.report_job.contract import JobView, ScheduleView
from libs.telemetry.services.report_service import IST, REPORTS

OPEN_JOBS = 3
SCHEDULES = 5
LIST_JOBS = 20
EVERY = ("daily", "weekly", "monthly")
RUN_HOUR = 2  # schedules run at 02:00 IST
KEEP_DAYS = 7  # a finished report can be fetched for 7 days
ID_FORM = re.compile(r"[0-9a-fA-F-]{36}\Z", re.ASCII)


def next_run(after: datetime, every: str, previous: datetime | None = None) -> datetime:
    """The next 02:00 IST strictly after `after`; with `previous`, the next step of the rhythm from it (so a late worker does not drift)."""
    if previous is None:
        day = after.astimezone(IST).date()
        candidate = datetime.combine(day, time(RUN_HOUR), IST)
        return candidate if candidate > after else candidate + timedelta(days=1)
    moment = previous.astimezone(IST)
    while moment <= after:
        if every == "daily":
            moment += timedelta(days=1)
        elif every == "weekly":
            moment += timedelta(days=7)
        else:
            year, month = (moment.year + (moment.month == 12), moment.month % 12 + 1)
            moment = moment.replace(year=year, month=month, day=min(moment.day, 28))
    return moment


class ReportJobService:
    """
    @class ReportJobService
    @story US-API06-013
    @subtask ST-API06-013-BE-04
    @contract C-API06-02, C-API06-03
    @owasp A01 A03 A04 A09 AC-SEC-API-06-05 AC-SEC-API-06-06
    In plain words: `request`, `jobs`, `link`, `download`, `add_schedule`, `schedules`, `remove_schedule`. Every call is for the tenant Administrator of the session, except `download`, whose credential is the signed link.
    @dependencies UnitOfWorkService, ReportJobRepository, ReportService, SignedLinkService, audit
    Class RTM: US-API06-013 | ST-API06-013-BE-04 | C-API06-02 | A01 A03 A04 A09
    """

    def __init__(self, unit: Any, bound: Callable[[Any], Any], reports: Any, links: Any, audit: Any, clock: ClockService | None = None) -> None:
        self._unit, self._bound, self._reports, self._links, self._audit = unit, bound, reports, links, audit
        self._clock = clock or ClockService()

    @staticmethod
    def _tenant(actor: Principal) -> uuid.UUID:
        try:
            role, tenant = int(actor.role), uuid.UUID(str(actor.tenant_id))  # type: ignore[arg-type]
        except (TypeError, ValueError):
            raise ForbiddenException("no_tenant") from None
        if role != int(RoleCode.TENANT_ADMIN):
            raise ForbiddenException("role_not_allowed")
        return tenant

    @staticmethod
    def _id(value: Any) -> uuid.UUID:
        if isinstance(value, uuid.UUID):
            return value
        if not isinstance(value, str) or not ID_FORM.match(value):
            raise ReportJobNotFoundException()
        try:
            return uuid.UUID(value)
        except ValueError:
            raise ReportJobNotFoundException() from None

    async def _run(self, actor: Principal, tenant: uuid.UUID, step: Callable[[Any], Any]) -> None:
        await self._unit.run(TenantScope.for_tenant(str(tenant), str(actor.subject_id)), [lambda session: step(self._bound(session))])

    @staticmethod
    def _job(j: JobView) -> dict[str, Any]:
        return {"id": str(j.id), "type": j.kind, "from": j.first_day.isoformat(), "to": j.last_day.isoformat(), "gate": j.gate, "state": j.state, "created_at": j.created_at.isoformat(),
                "finished_at": None if j.finished_at is None else j.finished_at.isoformat(), "expires_at": None if j.expires_at is None else j.expires_at.isoformat(), "rows": j.row_count,
                "scheduled": j.schedule_id is not None, "failure": j.failure}

    @staticmethod
    def _schedule(s: ScheduleView) -> dict[str, Any]:
        return {"id": str(s.id), "type": s.kind, "gate": s.gate, "every": s.every, "days": s.days, "active": s.active, "next_run": s.next_run_at.isoformat()}

    async def request(self, actor: Principal, query: dict[str, Any]) -> dict[str, Any]:
        tenant = self._tenant(actor)
        kind, first, last, gate = self._reports.plan(actor, query)
        if gate is not None and gate not in {g["id"] for g in await self._reports.gates(actor)}:
            raise InvalidRequestException([("gate", "unknown")])
        job_id, made = uuid.uuid4(), {}

        async def act(repo: Any) -> None:
            if await repo.count_open(tenant) >= OPEN_JOBS:
                raise TooManyReportJobsException()
            await repo.create_job(tenant, job_id, str(actor.subject_id), kind, first, last, gate, None)
            made["job"] = await repo.get_job(tenant, job_id)

        await self._run(actor, tenant, act)
        await self._audit(actor, tenant, "report_job_requested", {"job": str(job_id), "type": kind, "from": first.isoformat(), "to": last.isoformat(), "gate": gate})
        return self._job(made["job"])

    async def jobs(self, actor: Principal) -> list[dict[str, Any]]:
        tenant, found = self._tenant(actor), []

        async def act(repo: Any) -> None:
            found.extend(await repo.list_jobs(tenant, LIST_JOBS))

        await self._run(actor, tenant, act)
        return [self._job(j) for j in found]

    async def job(self, actor: Principal, job_id: Any) -> dict[str, Any]:
        tenant, wanted, found = self._tenant(actor), self._id(job_id), []

        async def act(repo: Any) -> None:
            found.append(await repo.get_job(tenant, wanted))

        await self._run(actor, tenant, act)
        if found[0] is None:
            raise ReportJobNotFoundException()
        return self._job(found[0])

    async def link(self, actor: Principal, job_id: Any) -> dict[str, Any]:
        """A signed link to a finished report of the tenant (not expired). The link works 10 minutes; the issue is recorded."""
        tenant, wanted = self._tenant(actor), self._id(job_id)
        found: list[Any] = []

        async def act(repo: Any) -> None:
            found.append(await repo.get_job(tenant, wanted))

        await self._run(actor, tenant, act)
        job = found[0]
        if job is None or job.state != "done" or (job.expires_at is not None and job.expires_at <= self._clock.now_utc()):
            raise ReportJobNotFoundException()
        token, seconds = self._links.issue(tenant, wanted)
        await self._audit(actor, tenant, "report_link_issued", {"job": str(wanted), "type": job.kind})
        return {"download_path": f"/admin/v1/reports/download?token={token}", "expires_in_seconds": seconds, "file_name": job.file_name}

    def link_is_good(self, token: object) -> bool:
        """True for a token that is signed, whole and not past its end (the guard of the download route)."""
        return self._links.verify(token) is not None

    async def download(self, token: object) -> tuple[str, str]:
        """The CSV text and file name for a good link; any bad, old or expired link, and a report that has expired, is the same 404."""
        who = self._links.verify(token)
        if who is None:
            raise ReportJobNotFoundException()
        tenant, job = who
        found: list[Any] = []

        async def act(repo: Any) -> None:
            found.append(await repo.content(tenant, job))

        reader = Principal(kind=KIND_USER, subject_id=f"report-link:{job}", tenant_id=str(tenant), role=int(RoleCode.TENANT_ADMIN))
        await self._run(reader, tenant, act)
        row = found[0]
        if row is None or row[0] != "done" or row[2] is None or (row[3] is not None and row[3] <= self._clock.now_utc()):
            raise ReportJobNotFoundException()
        await self._audit(reader, tenant, "report_link_downloaded", {"job": str(job)})
        return row[2], row[1] or "report.csv"

    async def add_schedule(self, actor: Principal, query: dict[str, Any]) -> dict[str, Any]:
        tenant = self._tenant(actor)
        kind, every, gate = query.get("type"), query.get("every"), query.get("gate") or None
        days = query.get("days")
        problems: list[tuple[str, str]] = []
        if kind not in REPORTS:
            problems.append(("type", "invalid"))
        if every not in EVERY:
            problems.append(("every", "invalid"))
        if isinstance(days, bool) or not isinstance(days, int) or not 1 <= days <= 31:
            problems.append(("days", "invalid"))
        if gate is not None and (not isinstance(gate, str) or not re.fullmatch(r"[A-Za-z0-9_.-]{1,100}", gate)):
            problems.append(("gate", "invalid"))
        if problems:
            raise InvalidRequestException(problems)
        if gate is not None and gate not in {g["id"] for g in await self._reports.gates(actor)}:
            raise InvalidRequestException([("gate", "unknown")])
        schedule_id, first_run, made = uuid.uuid4(), next_run(self._clock.now_utc(), every), {}

        async def act(repo: Any) -> None:
            if await repo.count_schedules(tenant) >= SCHEDULES:
                raise TooManyReportJobsException()
            await repo.create_schedule(tenant, schedule_id, str(actor.subject_id), kind, gate, every, days, first_run)
            made["s"] = next(s for s in await repo.list_schedules(tenant) if s.id == schedule_id)

        await self._run(actor, tenant, act)
        await self._audit(actor, tenant, "report_schedule_added", {"schedule": str(schedule_id), "type": kind, "every": every, "days": days, "gate": gate})
        return self._schedule(made["s"])

    async def schedules(self, actor: Principal) -> list[dict[str, Any]]:
        tenant, found = self._tenant(actor), []

        async def act(repo: Any) -> None:
            found.extend(await repo.list_schedules(tenant))

        await self._run(actor, tenant, act)
        return [self._schedule(s) for s in found]

    async def remove_schedule(self, actor: Principal, schedule_id: Any) -> None:
        tenant, wanted, gone = self._tenant(actor), self._id(schedule_id), []

        async def act(repo: Any) -> None:
            gone.append(await repo.delete_schedule(tenant, wanted))

        await self._run(actor, tenant, act)
        if not gone[0]:
            raise ReportJobNotFoundException()
        await self._audit(actor, tenant, "report_schedule_removed", {"schedule": str(wanted)})
