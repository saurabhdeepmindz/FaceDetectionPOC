"""
@file     libs/audit/repositories/check_log_read/database.py
@module   Audit log
@description
  CheckLogReadDatabaseRepository.
  In plain words: the PostgreSQL version; one fixed statement with bound values, so nothing a person types is put into SQL.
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
from datetime import datetime
from typing import Any

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.audit.repositories.check_log_read.contract import (
    CheckLogEntry,
    CheckLogFilter,
    CheckLogReadRepository,
)

PAGE = text(
    "SELECT id, occurred_at, key_prefix, group_id, call, outcome, reason_code, request_id, timings_ms, strictness_used, liveness_pass_mark, photos_count, (SELECT d.name FROM devices d WHERE d.key_id = check_log.key_prefix) FROM check_log "
    "WHERE occurred_at >= :start AND occurred_at < :end AND is_test = false "
    "AND (CAST(:outcome AS text) IS NULL OR outcome = :outcome) AND (CAST(:call AS text) IS NULL OR call = :call) "
    "AND (CAST(:group_id AS text) IS NULL OR group_id = :group_id) AND (CAST(:key_prefix AS text) IS NULL OR key_prefix = :key_prefix) "
    "AND (CAST(:request_id AS text) IS NULL OR request_id = :request_id) "
    "AND (CAST(:at AS timestamptz) IS NULL OR (occurred_at, id) < (CAST(:at AS timestamptz), CAST(:after_id AS uuid))) "
    "ORDER BY occurred_at DESC, id DESC LIMIT :limit"
)
ONE = text("SELECT id, occurred_at, key_prefix, group_id, call, outcome, reason_code, request_id, timings_ms, strictness_used, liveness_pass_mark, photos_count, (SELECT d.name FROM devices d WHERE d.key_id = check_log.key_prefix) FROM check_log WHERE request_id = :request_id AND is_test = false ORDER BY occurred_at DESC LIMIT 1")


def _entry(r: Any) -> CheckLogEntry:
    timings = {str(k): float(v) for k, v in (r[8] or {}).items() if isinstance(v, (int, float)) and not isinstance(v, bool)}
    return CheckLogEntry(
        r[0] if isinstance(r[0], uuid.UUID) else uuid.UUID(str(r[0])), r[1], str(r[2]), str(r[3]), str(r[4]), str(r[5]), None if r[6] is None else str(r[6]), str(r[7]),
        timings, None if r[9] is None else str(r[9]), None if r[10] is None else float(r[10]), int(r[11] or 0), None if r[12] is None else str(r[12]),
    )


class CheckLogReadDatabaseRepository(CheckLogReadRepository):
    """
    @class CheckLogReadDatabaseRepository
    @story US-TEN07-002, US-TEN07-003
    @subtask ST-TEN07-002-BE-05
    In plain words: two reads, a page and one row.
    @dependencies AsyncSession
    Class RTM: US-TEN07-002 | ST-TEN07-002-BE-05 | C-TEN07-01 | A01 A03
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def page(self, flt: CheckLogFilter, after: tuple[datetime, uuid.UUID] | None, limit: int) -> list[CheckLogEntry]:
        params = {
            "start": flt.start, "end": flt.end, "outcome": flt.outcome, "call": flt.call, "group_id": flt.group_id, "key_prefix": flt.key_prefix,
            "request_id": flt.request_id, "at": None if after is None else after[0], "after_id": None if after is None else str(after[1]), "limit": limit,
        }
        return [_entry(r) for r in (await self._session.execute(PAGE, params)).all()]

    async def one(self, request_id: str) -> CheckLogEntry | None:
        row = (await self._session.execute(ONE, {"request_id": request_id})).first()
        return None if row is None else _entry(row)
