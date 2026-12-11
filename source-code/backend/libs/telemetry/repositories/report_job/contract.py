"""
@file     libs/telemetry/repositories/report_job/contract.py
@module   Reports
@description
  The port of the report job store.
  In plain words: what the service and the worker may ask of the tables; the tenant is in every call except the three the platform role runs to find work (next_queued, due_schedules, expire_old).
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
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date, datetime


@dataclass(frozen=True)
class JobView:
    """A report job as the service sees it (the content is read apart, by `content`)."""

    id: uuid.UUID
    tenant_id: uuid.UUID
    kind: str
    first_day: date
    last_day: date
    gate: str | None
    state: str
    created_at: datetime
    finished_at: datetime | None
    expires_at: datetime | None
    row_count: int
    file_name: str | None
    failure: str | None
    schedule_id: uuid.UUID | None


@dataclass(frozen=True)
class ScheduleView:
    id: uuid.UUID
    tenant_id: uuid.UUID
    kind: str
    gate: str | None
    every: str
    days: int
    active: bool
    next_run_at: datetime
    last_job_id: uuid.UUID | None
    created_by: str


class ReportJobRepository(ABC):
    @abstractmethod
    async def create_job(self, tenant_id: uuid.UUID, job_id: uuid.UUID, requested_by: str, kind: str, first: date, last: date, gate: str | None, schedule_id: uuid.UUID | None) -> None: ...

    @abstractmethod
    async def count_open(self, tenant_id: uuid.UUID) -> int: ...

    @abstractmethod
    async def list_jobs(self, tenant_id: uuid.UUID, limit: int) -> list[JobView]: ...

    @abstractmethod
    async def get_job(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> JobView | None: ...

    @abstractmethod
    async def requested_by(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> str | None: ...

    @abstractmethod
    async def next_queued(self) -> tuple[uuid.UUID, uuid.UUID] | None: ...

    @abstractmethod
    async def claim(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> bool: ...

    @abstractmethod
    async def finish(self, tenant_id: uuid.UUID, job_id: uuid.UUID, file_name: str, content: str, rows: int, expires_at: datetime) -> None: ...

    @abstractmethod
    async def fail(self, tenant_id: uuid.UUID, job_id: uuid.UUID, code: str) -> None: ...

    @abstractmethod
    async def content(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> tuple[str, str | None, str, datetime | None] | None:
        """(state, file name or None, the CSV text or None, expires_at) of one job of the tenant."""

    @abstractmethod
    async def expire_old(self, now: datetime) -> int: ...

    @abstractmethod
    async def create_schedule(self, tenant_id: uuid.UUID, schedule_id: uuid.UUID, created_by: str, kind: str, gate: str | None, every: str, days: int, next_run_at: datetime) -> None: ...

    @abstractmethod
    async def count_schedules(self, tenant_id: uuid.UUID) -> int: ...

    @abstractmethod
    async def list_schedules(self, tenant_id: uuid.UUID) -> list[ScheduleView]: ...

    @abstractmethod
    async def delete_schedule(self, tenant_id: uuid.UUID, schedule_id: uuid.UUID) -> int: ...

    @abstractmethod
    async def due_schedules(self, now: datetime, limit: int) -> list[ScheduleView]: ...

    @abstractmethod
    async def advance_schedule(self, tenant_id: uuid.UUID, schedule_id: uuid.UUID, next_run_at: datetime, last_job_id: uuid.UUID) -> None: ...
