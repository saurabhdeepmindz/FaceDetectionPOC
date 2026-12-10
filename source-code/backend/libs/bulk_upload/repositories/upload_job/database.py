"""
@file     libs/bulk_upload/repositories/upload_job/database.py
@module   Bulk upload
@description
  The PostgreSQL version of the bulk upload store.
  In plain words: the tenant is in every statement except next_pending, which the platform role runs to find work.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN03-003, US-TEN03-004
@subtask  ST-TEN03-003-BE-02
@contract C-TEN03-03
@owasp   A01 A03 A04 AC-SEC-TEN-10-02
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import column, delete, func, select, table, update
from sqlalchemy.ext.asyncio import AsyncSession

from libs.bulk_upload.models.upload_job_model import UploadJobModel, UploadJobPhotoModel, UploadJobRowModel
from libs.bulk_upload.repositories.upload_job.contract import (
    JobView,
    NewRow,
    PendingRow,
    RowView,
    UploadJobRepository,
)

J, R, P = UploadJobModel, UploadJobRowModel, UploadJobPhotoModel
SITES = table("sites", column("tenant_id"), column("site_id"), column("name"), column("state"))
EMPLOYEES = table("employees", column("tenant_id"), column("group_id"), column("external_user_id"))


class UploadJobDatabaseRepository(UploadJobRepository):
    """
    @class UploadJobDatabaseRepository
    @story US-TEN03-003
    @subtask ST-TEN03-003-BE-02
    @owasp A01 A02 AC-SEC-TEN-10-02
    In plain words: the three tables; groups and employees are read with plain table references so no other library is imported.
    @dependencies UploadJobModel, UploadJobRowModel, UploadJobPhotoModel
    Class RTM: US-TEN03-003 | ST-TEN03-003-BE-02 | C-TEN03-03 | A01 A02 AC-SEC-TEN-10-02
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(self, tenant_id: uuid.UUID, job_id: uuid.UUID, created_by: str, rows: list[NewRow]) -> uuid.UUID:
        pending = [r for r in rows if r.result == "pending"]
        job = J(id=job_id, tenant_id=tenant_id, created_by=created_by, state="queued" if pending else "done", total=len(rows),
                processed=len(rows) - len(pending), accepted=0, refused=len(rows) - len(pending))
        if not pending:
            job.finished_at = func.now()
        self._session.add(job)
        await self._session.flush()
        for r in rows:
            self._session.add(R(tenant_id=tenant_id, job_id=job.id, row_no=r.row_no, employee_id=r.employee_id, name=r.name, group_id=r.group_id,
                                result=r.result, reason_code=r.reason_code, hint=r.hint))
            if r.sealed is not None:
                self._session.add(P(tenant_id=tenant_id, job_id=job.id, row_no=r.row_no, sealed=r.sealed))
        await self._session.flush()
        return job.id

    async def get(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> JobView | None:
        j = (await self._session.execute(select(J).where(J.tenant_id == tenant_id, J.id == job_id))).scalar_one_or_none()
        return None if j is None else JobView(str(j.id), j.state, j.total, j.processed, j.accepted, j.refused)

    async def rows(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> list[RowView]:
        stmt = select(R).where(R.tenant_id == tenant_id, R.job_id == job_id).order_by(R.row_no)
        return [RowView(r.row_no, r.employee_id, r.name, r.group_id, r.result, r.reason_code, r.hint) for r in (await self._session.execute(stmt)).scalars()]

    async def groups(self, tenant_id: uuid.UUID) -> list[tuple[str, str, str]]:
        stmt = select(SITES.c.site_id, SITES.c.name, SITES.c.state).where(SITES.c.tenant_id == tenant_id)
        return [(a, b, c) for a, b, c in (await self._session.execute(stmt)).all()]

    async def existing(self, tenant_id: uuid.UUID, employee_ids: list[str]) -> set[tuple[str, str]]:
        if not employee_ids:
            return set()
        stmt = select(EMPLOYEES.c.group_id, EMPLOYEES.c.external_user_id).where(EMPLOYEES.c.tenant_id == tenant_id, EMPLOYEES.c.external_user_id.in_(employee_ids))
        return {(a, b) for a, b in (await self._session.execute(stmt)).all()}

    async def next_pending(self) -> tuple[uuid.UUID, uuid.UUID] | None:
        stmt = select(J.tenant_id, J.id).where(J.state.in_(("queued", "running"))).order_by(J.created_at).limit(1)
        found = (await self._session.execute(stmt)).first()
        return None if found is None else (found[0], found[1])

    async def stale_jobs(self, cutoff: datetime) -> list[tuple[uuid.UUID, uuid.UUID]]:
        stmt = select(J.tenant_id, J.id).where(J.state.in_(("queued", "running")), J.created_at < cutoff).order_by(J.created_at)
        return [(row[0], row[1]) for row in (await self._session.execute(stmt)).all()]

    async def expire_job(self, tenant_id: uuid.UUID, job_id: uuid.UUID, reason_code: str, hint: str) -> int:
        job: Any = (await self._session.execute(select(J).where(J.tenant_id == tenant_id, J.id == job_id).with_for_update())).scalar_one_or_none()
        if job is None:
            return 0
        refused = (await self._session.execute(update(R).where(R.tenant_id == tenant_id, R.job_id == job_id, R.result == "pending").values(result="refused", reason_code=reason_code, hint=hint))).rowcount or 0
        await self._session.execute(delete(P).where(P.tenant_id == tenant_id, P.job_id == job_id))
        job.processed, job.refused, job.state, job.finished_at = job.processed + refused, job.refused + refused, "done", func.now()
        return int(refused)

    async def pending(self, tenant_id: uuid.UUID, job_id: uuid.UUID, limit: int) -> list[PendingRow]:
        stmt = (select(R.row_no, R.employee_id, R.name, R.group_id, P.sealed).join(P, (P.job_id == R.job_id) & (P.row_no == R.row_no))
                .where(R.tenant_id == tenant_id, R.job_id == job_id, R.result == "pending").order_by(R.row_no).limit(limit))
        return [PendingRow(*row) for row in (await self._session.execute(stmt)).all()]

    async def finish_row(self, tenant_id: uuid.UUID, job_id: uuid.UUID, row_no: int, result: str, reason_code: str | None, hint: str | None) -> None:
        await self._session.execute(update(R).where(R.tenant_id == tenant_id, R.job_id == job_id, R.row_no == row_no).values(result=result, reason_code=reason_code, hint=hint))
        await self._session.execute(delete(P).where(P.tenant_id == tenant_id, P.job_id == job_id, P.row_no == row_no))
        job: Any = (await self._session.execute(select(J).where(J.tenant_id == tenant_id, J.id == job_id).with_for_update())).scalar_one()
        job.processed, job.accepted, job.refused = job.processed + 1, job.accepted + (result == "accepted"), job.refused + (result != "accepted")
        left = (await self._session.execute(select(func.count()).select_from(R).where(R.tenant_id == tenant_id, R.job_id == job_id, R.result == "pending"))).scalar_one()
        job.state = "running" if left else "done"
        if not left:
            job.finished_at = func.now()
        await self._session.flush()
