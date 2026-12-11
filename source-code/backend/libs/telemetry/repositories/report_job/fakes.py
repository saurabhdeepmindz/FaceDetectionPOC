"""
@file     libs/telemetry/repositories/report_job/fakes.py
@module   Reports
@description
  A memory store for the report job tests.
  In plain words: the same behaviour as the tables, kept in lists; the tenant filter is applied in every call.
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

from libs.telemetry.repositories.report_job.contract import JobView, ReportJobRepository, ScheduleView


class MemoryReportJobRepository(ReportJobRepository):
    """One shared store; call it directly (the unit of work of a test just runs the steps)."""

    def __init__(self, clock=None) -> None:
        self.jobs: dict[uuid.UUID, dict] = {}
        self.schedules: dict[uuid.UUID, dict] = {}
        self._clock = clock

    def __call__(self, session):  # the "bound" factory of a unit of work
        return self

    def _now(self) -> datetime:
        return self._clock.now_utc() if self._clock else datetime.now().astimezone()

    @staticmethod
    def _view(j: dict) -> JobView:
        return JobView(j["id"], j["tenant_id"], j["kind"], j["first_day"], j["last_day"], j["gate"], j["state"], j["created_at"], j.get("finished_at"), j.get("expires_at"),
                       j.get("row_count", 0), j.get("file_name"), j.get("failure"), j.get("schedule_id"))

    async def create_job(self, tenant_id, job_id, requested_by, kind, first: date, last: date, gate, schedule_id) -> None:
        self.jobs[job_id] = {"id": job_id, "tenant_id": tenant_id, "requested_by": requested_by, "kind": kind, "first_day": first, "last_day": last, "gate": gate, "state": "queued",
                             "schedule_id": schedule_id, "created_at": self._now(), "content": None}

    async def count_open(self, tenant_id) -> int:
        return sum(1 for j in self.jobs.values() if j["tenant_id"] == tenant_id and j["state"] in ("queued", "running"))

    async def list_jobs(self, tenant_id, limit) -> list[JobView]:
        mine = [j for j in self.jobs.values() if j["tenant_id"] == tenant_id]
        return [self._view(j) for j in sorted(mine, key=lambda j: j["created_at"], reverse=True)[:limit]]

    async def get_job(self, tenant_id, job_id):
        j = self.jobs.get(job_id)
        return self._view(j) if j and j["tenant_id"] == tenant_id else None

    async def requested_by(self, tenant_id, job_id):
        j = self.jobs.get(job_id)
        return j["requested_by"] if j and j["tenant_id"] == tenant_id else None

    async def next_queued(self):
        queued = sorted((j for j in self.jobs.values() if j["state"] == "queued"), key=lambda j: j["created_at"])
        return (queued[0]["tenant_id"], queued[0]["id"]) if queued else None

    async def claim(self, tenant_id, job_id) -> bool:
        j = self.jobs.get(job_id)
        if j and j["tenant_id"] == tenant_id and j["state"] == "queued":
            j["state"] = "running"
            return True
        return False

    async def finish(self, tenant_id, job_id, file_name, content, rows, expires_at) -> None:
        j = self.jobs[job_id]
        assert j["tenant_id"] == tenant_id
        j.update(state="done", file_name=file_name, content=content, row_count=rows, expires_at=expires_at, finished_at=self._now())

    async def fail(self, tenant_id, job_id, code) -> None:
        j = self.jobs[job_id]
        assert j["tenant_id"] == tenant_id
        j.update(state="failed", failure=code[:64], finished_at=self._now())

    async def content(self, tenant_id, job_id):
        j = self.jobs.get(job_id)
        return (j["state"], j.get("file_name"), j.get("content"), j.get("expires_at")) if j and j["tenant_id"] == tenant_id else None

    async def expire_old(self, now) -> int:
        n = 0
        for j in self.jobs.values():
            if j["state"] == "done" and j.get("expires_at") and j["expires_at"] < now:
                j.update(state="expired", content=None)
                n += 1
        return n

    async def create_schedule(self, tenant_id, schedule_id, created_by, kind, gate, every, days, next_run_at) -> None:
        self.schedules[schedule_id] = {"id": schedule_id, "tenant_id": tenant_id, "created_by": created_by, "kind": kind, "gate": gate, "every": every, "days": days, "active": True,
                                       "next_run_at": next_run_at, "last_job_id": None, "created_at": self._now()}

    @staticmethod
    def _sview(s: dict) -> ScheduleView:
        return ScheduleView(s["id"], s["tenant_id"], s["kind"], s["gate"], s["every"], s["days"], s["active"], s["next_run_at"], s["last_job_id"], s["created_by"])

    async def count_schedules(self, tenant_id) -> int:
        return sum(1 for s in self.schedules.values() if s["tenant_id"] == tenant_id)

    async def list_schedules(self, tenant_id) -> list[ScheduleView]:
        return [self._sview(s) for s in sorted((s for s in self.schedules.values() if s["tenant_id"] == tenant_id), key=lambda s: s["created_at"])]

    async def delete_schedule(self, tenant_id, schedule_id) -> int:
        s = self.schedules.get(schedule_id)
        if s and s["tenant_id"] == tenant_id:
            del self.schedules[schedule_id]
            return 1
        return 0

    async def due_schedules(self, now, limit) -> list[ScheduleView]:
        return [self._sview(s) for s in sorted((s for s in self.schedules.values() if s["active"] and s["next_run_at"] <= now), key=lambda s: s["next_run_at"])[:limit]]

    async def advance_schedule(self, tenant_id, schedule_id, next_run_at, last_job_id) -> None:
        s = self.schedules[schedule_id]
        assert s["tenant_id"] == tenant_id
        s.update(next_run_at=next_run_at, last_job_id=last_job_id)
