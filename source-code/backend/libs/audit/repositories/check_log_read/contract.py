"""
@file     libs/audit/repositories/check_log_read/contract.py
@module   Audit log
@description
  CheckLogReadRepository (contract).
  In plain words: what the audit log page reads for one tenant: a page of check rows, one check by its id.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN07-002, US-TEN07-003, US-TEN07-004
@subtask  ST-TEN07-002-BE-05
@contract C-TEN07-01, C-TEN07-02, C-TEN07-03
@owasp   A01 A03 A09 AC-SEC-TEN-14-01
"""
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class CheckLogFilter:
    """What to look for: a time window (start included, end excluded) and optional exact matches."""

    start: datetime
    end: datetime
    outcome: str | None = None
    call: str | None = None
    group_id: str | None = None
    key_prefix: str | None = None
    request_id: str | None = None
    kind: str | None = None  # R127: passed, spoof or roaming
    search: str | None = None  # R127: part of a person's outside ID or name, a reason code or a check id


@dataclass(frozen=True)
class CheckLogEntry:
    """One stored call: only what the page shows, never a picture or a template."""

    entry_id: uuid.UUID
    occurred_at: datetime
    key_prefix: str
    group_id: str
    call: str
    outcome: str
    reason_code: str | None
    request_id: str
    timings_ms: dict[str, float] = field(default_factory=dict)
    strictness_used: str | None = None
    liveness_pass_mark: float | None = None
    photos_count: int = 0
    device_name: str | None = None
    external_user_id: str | None = None  # R127: the outside ID of the matched person; None for no person or an erased person
    match_score: float | None = None
    person_name: str | None = None  # read from the directory at the time of reading; None once the person is erased


class CheckLogReadRepository(ABC):
    """
    @class CheckLogReadRepository
    @story US-TEN07-002, US-TEN07-003
    @subtask ST-TEN07-002-BE-05
    In plain words: read-only; every call is for the session's tenant (row-level security is the second lock); test calls are never listed.
    @dependencies none
    Class RTM: US-TEN07-002 | ST-TEN07-002-BE-05 | C-TEN07-01 | A01
    """

    @abstractmethod
    async def page(self, flt: CheckLogFilter, after: tuple[datetime, uuid.UUID] | None, limit: int) -> list[CheckLogEntry]:
        """Newest first; the rows after the position `after` (time, id), at most `limit`."""

    @abstractmethod
    async def one(self, request_id: str) -> CheckLogEntry | None:
        """The newest row with this request id, or None."""
