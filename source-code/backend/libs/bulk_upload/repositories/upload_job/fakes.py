"""
@file     libs/bulk_upload/repositories/upload_job/fakes.py
@module   Bulk upload
@description
  An in-memory bulk upload store for the tests.
  In plain words: same behaviour as the PostgreSQL one; the test sets the groups and the existing employees.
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
import itertools
import uuid
from datetime import datetime

from libs.bulk_upload.repositories.upload_job.contract import (
    JobView,
    NewRow,
    PendingRow,
    RowView,
    UploadJobRepository,
)


class MemoryUploadJobRepository(UploadJobRepository):
    """
    @class MemoryUploadJobRepository
    @story US-TEN03-003
    @subtask ST-TEN03-003-BE-02
    In plain words: dicts keyed by tenant and job; `groups_of` and `people` are set by the test; `slots` holds the sealed photos so a test can see they are deleted.
    @dependencies UploadJobRepository
    Class RTM: US-TEN03-003 | ST-TEN03-003-BE-02 | C-TEN03-03
    """

    def __init__(self) -> None:
        self.jobs: dict[tuple[uuid.UUID, uuid.UUID], dict] = {}
        self.report: dict[tuple[uuid.UUID, uuid.UUID], dict[int, dict]] = {}
        self.slots: dict[tuple[uuid.UUID, uuid.UUID, int], str] = {}
        self.groups_of: dict[uuid.UUID, list[tuple[str, str, str]]] = {}
        self.people: dict[uuid.UUID, set[tuple[str, str]]] = {}
        self._order = itertools.count(1)

    async def create(self, tenant_id: uuid.UUID, job_id: uuid.UUID, created_by: str, rows: list[NewRow]) -> uuid.UUID:
        job = job_id
        pending = [r for r in rows if r.result == "pending"]
        refused = len(rows) - len(pending)
        self.jobs[(tenant_id, job)] = {"state": "queued" if pending else "done", "total": len(rows), "processed": refused, "accepted": 0, "refused": refused, "order": next(self._order), "by": created_by}
        self.report[(tenant_id, job)] = {r.row_no: {"row_no": r.row_no, "employee_id": r.employee_id, "name": r.name, "group_id": r.group_id, "result": r.result, "reason_code": r.reason_code, "hint": r.hint} for r in rows}
        for r in rows:
            if r.sealed is not None:
                self.slots[(tenant_id, job, r.row_no)] = r.sealed
        return job

    async def get(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> JobView | None:
        j = self.jobs.get((tenant_id, job_id))
        return None if j is None else JobView(str(job_id), j["state"], j["total"], j["processed"], j["accepted"], j["refused"])

    async def rows(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> list[RowView]:
        return [RowView(**v) for _, v in sorted(self.report.get((tenant_id, job_id), {}).items())]

    async def groups(self, tenant_id: uuid.UUID) -> list[tuple[str, str, str]]:
        return list(self.groups_of.get(tenant_id, []))

    async def existing(self, tenant_id: uuid.UUID, employee_ids: list[str]) -> set[tuple[str, str]]:
        return {p for p in self.people.get(tenant_id, set()) if p[1] in employee_ids}

    async def next_pending(self) -> tuple[uuid.UUID, uuid.UUID] | None:
        open_ = sorted(((j["order"], key) for key, j in self.jobs.items() if j["state"] in ("queued", "running")))
        return open_[0][1] if open_ else None

    async def stale_jobs(self, cutoff: datetime) -> list[tuple[uuid.UUID, uuid.UUID]]:
        return [key for key, j in self.jobs.items() if j["state"] in ("queued", "running") and j.get("created") is not None and j["created"] < cutoff]

    async def expire_job(self, tenant_id: uuid.UUID, job_id: uuid.UUID, reason_code: str, hint: str) -> int:
        report = self.report.get((tenant_id, job_id))
        job = self.jobs.get((tenant_id, job_id))
        if report is None or job is None:
            return 0
        waiting = [v for v in report.values() if v["result"] == "pending"]
        for v in waiting:
            v.update(result="refused", reason_code=reason_code, hint=hint)
        for key in [k for k in self.slots if k[:2] == (tenant_id, job_id)]:
            del self.slots[key]
        job["processed"] += len(waiting)
        job["refused"] += len(waiting)
        job["state"] = "done"
        return len(waiting)

    async def pending(self, tenant_id: uuid.UUID, job_id: uuid.UUID, limit: int) -> list[PendingRow]:
        rows = [v for _, v in sorted(self.report[(tenant_id, job_id)].items()) if v["result"] == "pending" and (tenant_id, job_id, v["row_no"]) in self.slots]
        return [PendingRow(v["row_no"], v["employee_id"], v["name"], v["group_id"], self.slots[(tenant_id, job_id, v["row_no"])]) for v in rows[:limit]]

    async def finish_row(self, tenant_id: uuid.UUID, job_id: uuid.UUID, row_no: int, result: str, reason_code: str | None, hint: str | None) -> None:
        self.report[(tenant_id, job_id)][row_no].update(result=result, reason_code=reason_code, hint=hint)
        self.slots.pop((tenant_id, job_id, row_no), None)
        j = self.jobs[(tenant_id, job_id)]
        j["processed"] += 1
        j["accepted" if result == "accepted" else "refused"] += 1
        j["state"] = "running" if any(v["result"] == "pending" for v in self.report[(tenant_id, job_id)].values()) else "done"
