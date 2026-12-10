"""
@file     libs/bulk_upload/repositories/upload_job/contract.py
@module   Bulk upload
@description
  The contract of the bulk upload store: create a job with its rows and photo slots, read a job and its report, and let the worker take and finish one row.
  In plain words: every call names the tenant; a photo is only ever a sealed text; the worker's next_pending is the one call that looks across tenants.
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
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class NewRow:
    """A row of the list as the service checked it: `pending` with a sealed photo, or `refused` with its reason."""

    row_no: int
    employee_id: str
    name: str
    group_id: str
    result: str
    reason_code: str | None
    hint: str | None
    sealed: str | None


@dataclass(frozen=True)
class JobView:
    id: str
    state: str
    total: int
    processed: int
    accepted: int
    refused: int


@dataclass(frozen=True)
class RowView:
    row_no: int
    employee_id: str
    name: str
    group_id: str
    result: str
    reason_code: str | None
    hint: str | None


@dataclass(frozen=True)
class PendingRow:
    row_no: int
    employee_id: str
    name: str
    group_id: str
    sealed: str


class UploadJobRepository(ABC):
    """
    @class UploadJobRepository
    @story US-TEN03-003
    @subtask ST-TEN03-003-BE-02
    In plain words: `create` writes the job, every row and every photo slot together; `finish_row` writes the result of one row, deletes its photo slot and updates the counts and the state together.
    @dependencies none
    Class RTM: US-TEN03-003 | ST-TEN03-003-BE-02 | C-TEN03-03
    """

    @abstractmethod
    async def create(self, tenant_id: uuid.UUID, job_id: uuid.UUID, created_by: str, rows: list[NewRow]) -> uuid.UUID:
        """The job id. A job with no pending row is `done` at once; otherwise `queued`."""

    @abstractmethod
    async def get(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> JobView | None:
        """The job of the tenant, or None."""

    @abstractmethod
    async def rows(self, tenant_id: uuid.UUID, job_id: uuid.UUID) -> list[RowView]:
        """The report rows in list order."""

    @abstractmethod
    async def groups(self, tenant_id: uuid.UUID) -> list[tuple[str, str, str]]:
        """(site id, name, state) of every group of the tenant."""

    @abstractmethod
    async def existing(self, tenant_id: uuid.UUID, employee_ids: list[str]) -> set[tuple[str, str]]:
        """(group id, employee ID) pairs that already exist among the given employee IDs."""

    @abstractmethod
    async def next_pending(self) -> tuple[uuid.UUID, uuid.UUID] | None:
        """(tenant, job) of the oldest job that still has a pending row, across tenants; None when there is none."""

    @abstractmethod
    async def pending(self, tenant_id: uuid.UUID, job_id: uuid.UUID, limit: int) -> list[PendingRow]:
        """The next pending rows with their sealed photos, in list order."""

    @abstractmethod
    async def stale_jobs(self, cutoff: datetime) -> list[tuple[uuid.UUID, uuid.UUID]]:
        """(tenant, job) of every job still queued or running that was made before the cut-off, across tenants."""

    @abstractmethod
    async def expire_job(self, tenant_id: uuid.UUID, job_id: uuid.UUID, reason_code: str, hint: str) -> int:
        """Refuse every pending row with the reason, delete every held photo of the job, count them in processed and refused, set the job `done`; returns the number of rows refused."""

    @abstractmethod
    async def finish_row(self, tenant_id: uuid.UUID, job_id: uuid.UUID, row_no: int, result: str, reason_code: str | None, hint: str | None) -> None:
        """Write the result, delete the photo slot, add one to processed and to accepted or refused, and set the job `running` or `done`."""
