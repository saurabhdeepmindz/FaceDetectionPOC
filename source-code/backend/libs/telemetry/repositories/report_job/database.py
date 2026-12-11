"""
@file     libs/telemetry/repositories/report_job/database.py
@module   Reports
@description
  The PostgreSQL version of the report job store.
  In plain words: every statement carries the tenant except the three the platform role runs to find work; the content is read only by the download.
@author   Project team
@version  0.1.0
@lld      EPIC-API-06
@lld-file docs/modules/API/lld/EPIC-API-06/LLD-EPIC-API-06-operations-and-reports-v0.2.md
@pseudo-source none (R120)
@lld-synced v0.2
@status   built
@story    US-API06-013
@subtask  ST-API06-013-BE-02
@owasp    A01 A03 A04 A09
"""
import uuid
from datetime import date, datetime
from typing import Any

from sqlalchemy import delete, func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from libs.telemetry.models.report_job_model import ReportJobModel, ReportScheduleModel
from libs.telemetry.repositories.report_job.contract import JobView, ReportJobRepository, ScheduleView

J, S = ReportJobModel, ReportScheduleModel


def _job(row: Any) -> JobView:
    return JobView(row.id, row.tenant_id, row.kind, row.first_day, row.last_day, row.gate, row.state, row.created_at, row.finished_at, row.expires_at, row.row_count,
                   row.file_name, row.failure, row.schedule_id)


def _schedule(row: Any) -> ScheduleView:
    return ScheduleView(row.id, row.tenant_id, row.kind, row.gate, row.every, row.days, row.active, row.next_run_at, row.last_job_id, row.created_by)


class ReportJobDatabaseRepository(ReportJobRepository):
    """
    @class ReportJobDatabaseRepository
    @story US-API06-013
    @subtask ST-API06-013-BE-02
    @owasp A01 A03 A04 AC-SEC-API-06-05
    In plain words: the two tables; the tenant is in every statement, and row-level security is the second lock.
    @dependencies ReportJobModel, ReportScheduleModel
    Class RTM: US-API06-013 | ST-API06-013-BE-02 | C-API06-02 | A01 A03 A04
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create_job(self, tenant_id: uuid.UUID, job_id: uuid.UUID, requested_by: str, kind: str, first: date, last: date, gate: str | None, schedule_id: uuid.UUID | None) -> None:
        self._session.add(J(id=job_id, tenant_id=tenant_id, requested_by=requested_by, kind=kind, first_day=first, last_day=last, gate=gate, state="queued", schedule_id=schedule_id))
        await self._session.flush()

    async def count_open(self, tenant_id: uuid.UUID) -> int:
        return int((await self._session.execute(select(func.count()).select_from(J).where(J.tenant_id == tenant_id, J.state.in_(("queued", "running"))))).scalar_one())

    async def list_jobs(self, tenant_id: uuid.UUID, limit: int) -> list[JobView]:
        rows = (await self._session.execute(select(J).where(J.tenant_id == tenant_id).order_by(J.created_at.desc()).limit(limit))).scalars().all()
        return [_job(r) for r in rows]

    async def get_job(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> JobView | None:
        row = (await self._session.execute(select(J).where(J.tenant_id == tenant_id, J.id == job_id))).scalar_one_or_none()
        return None if row is None else _job(row)

    async def requested_by(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> str | None:
        return (await self._session.execute(select(J.requested_by).where(J.tenant_id == tenant_id, J.id == job_id))).scalar_one_or_none()

    async def next_queued(self) -> tuple[uuid.UUID, uuid.UUID] | None:
        found = (await self._session.execute(select(J.tenant_id, J.id).where(J.state == "queued").order_by(J.created_at).limit(1))).first()
        return None if found is None else (found[0], found[1])

    async def claim(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> bool:
        result = await self._session.execute(update(J).where(J.tenant_id == tenant_id, J.id == job_id, J.state == "queued").values(state="running"))
        return bool(result.rowcount)  # type: ignore[attr-defined]

    async def finish(self, tenant_id: uuid.UUID, job_id: uuid.UUID, file_name: str, content: str, rows: int, expires_at: datetime) -> None:
        await self._session.execute(update(J).where(J.tenant_id == tenant_id, J.id == job_id).values(state="done", file_name=file_name, content=content, row_count=rows,
                                                                                                  expires_at=expires_at, finished_at=func.now()))

    async def fail(self, tenant_id: uuid.UUID, job_id: uuid.UUID, code: str) -> None:
        await self._session.execute(update(J).where(J.tenant_id == tenant_id, J.id == job_id).values(state="failed", failure=code[:64], finished_at=func.now()))

    async def content(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> tuple[str, str | None, str | None, datetime | None] | None:
        row = (await self._session.execute(select(J.state, J.file_name, J.content, J.expires_at).where(J.tenant_id == tenant_id, J.id == job_id))).first()
        return None if row is None else (row[0], row[1], row[2], row[3])

    async def expire_old(self, now: datetime) -> int:
        result = await self._session.execute(update(J).where(J.state == "done", J.expires_at < now).values(state="expired", content=None))
        return int(result.rowcount or 0)  # type: ignore[attr-defined]

    async def create_schedule(self, tenant_id: uuid.UUID, schedule_id: uuid.UUID, created_by: str, kind: str, gate: str | None, every: str, days: int, next_run_at: datetime) -> None:
        self._session.add(S(id=schedule_id, tenant_id=tenant_id, created_by=created_by, kind=kind, gate=gate, every=every, days=days, active=True, next_run_at=next_run_at))
        await self._session.flush()

    async def count_schedules(self, tenant_id: uuid.UUID) -> int:
        return int((await self._session.execute(select(func.count()).select_from(S).where(S.tenant_id == tenant_id))).scalar_one())

    async def list_schedules(self, tenant_id: uuid.UUID) -> list[ScheduleView]:
        rows = (await self._session.execute(select(S).where(S.tenant_id == tenant_id).order_by(S.created_at))).scalars().all()
        return [_schedule(r) for r in rows]

    async def delete_schedule(self, tenant_id: uuid.UUID, schedule_id: uuid.UUID) -> int:
        result = await self._session.execute(delete(S).where(S.tenant_id == tenant_id, S.id == schedule_id))
        return int(result.rowcount or 0)  # type: ignore[attr-defined]

    async def due_schedules(self, now: datetime, limit: int) -> list[ScheduleView]:
        rows = (await self._session.execute(select(S).where(S.active.is_(True), S.next_run_at <= now).order_by(S.next_run_at).limit(limit))).scalars().all()
        return [_schedule(r) for r in rows]

    async def advance_schedule(self, tenant_id: uuid.UUID, schedule_id: uuid.UUID, next_run_at: datetime, last_job_id: uuid.UUID) -> None:
        await self._session.execute(update(S).where(S.tenant_id == tenant_id, S.id == schedule_id).values(next_run_at=next_run_at, last_job_id=last_job_id))
