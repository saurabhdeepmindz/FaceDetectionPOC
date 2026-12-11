"""
@file     libs/pipeline/repositories/check_log/database.py
@module   Device API: call log
@description
  Writes one call row to check_log (CheckLogPort on PostgreSQL). `with_session` joins a unit of work.
  In plain words: opens its own short transaction, binds the tenant for row-level security, inserts the row with bound values, commits.
  A failure is raised, never hidden. (Joining the usage count in one transaction waits for the usage counter.)
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-05
@pseudo-source none (item 3 wiring; change-list item 90)
@lld-synced v0.1
@status   built
@story    US-API01-010
@subtask  ST-API01-010-BE-01
@owasp    A09 AC-SEC-API-01-20
"""
import uuid
from collections.abc import Callable
from datetime import datetime
from typing import Any

from sqlalchemy import text

from libs.pipeline.ports.check_log_port import CallRow

BIND = text("SELECT set_config('app.tenant_id', :tenant_id, true)")
INSERT = text(
    "INSERT INTO check_log (occurred_at, tenant_id, key_prefix, group_id, call, outcome, reason_code, request_id, timings_ms, "
    "gate_figures, strictness_used, liveness_pass_mark, photos_count, is_test, old_template_version, new_template_version, external_user_id, match_score) "
    "VALUES (:occurred_at, :tenant_id, :key_prefix, :group_id, :call, :outcome, :reason_code, :request_id, CAST(:timings_ms AS json), "
    "CAST(:gate_figures AS json), :strictness_used, :liveness_pass_mark, :photos_count, :is_test, :old_template_version, :new_template_version, :external_user_id, :match_score)"
)


class CheckLogDatabaseRepository:
    """
    @class CheckLogDatabaseRepository
    @story US-API01-010
    @subtask ST-API01-010-BE-01
    In plain words: `write(row)` stores one CallRow for its tenant.
    @dependencies async session factory, CallRow
    Class RTM: US-API01-010 | ST-API01-010-BE-01 | no contract | A09 AC-SEC-API-01-20
    """

    def __init__(self, session_factory: Callable[[], Any] | None, session: Any = None) -> None:
        self._factory, self._session = session_factory, session

    def with_session(self, session: Any) -> "CheckLogDatabaseRepository":
        """The same writer on the session of a running unit of work (the tenant is already bound there)."""
        return CheckLogDatabaseRepository(None, session)

    async def write(self, row: CallRow) -> None:
        import json

        values = {**row.__dict__, "tenant_id": uuid.UUID(row.tenant_id), "occurred_at": datetime.fromisoformat(row.occurred_at),
                  "timings_ms": json.dumps(row.timings_ms), "gate_figures": json.dumps(row.gate_figures)}
        if self._session is not None:
            await self._session.execute(INSERT, values)
            return
        async with self._factory() as session, session.begin():
            await session.execute(BIND, {"tenant_id": row.tenant_id})
            await session.execute(INSERT, values)
