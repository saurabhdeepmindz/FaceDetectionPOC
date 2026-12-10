"""
@file     libs/audit/repositories/policy_change_read/database.py
@module   Audit Log Viewer
@description
  The read of policy-change rows of the audit log (action admin_action, event policy_changed) with the name of the person.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-004
@subtask  ST-TEN06-004-BE-03
@contract C-TEN06-03
@owasp   A01 A09 AC-SEC-TEN-14-01
"""
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.audit.repositories.policy_change_read.contract import PolicyChange, PolicyChangeReadRepository

CHANGES = text(
    "SELECT a.created_at, u.username, a.details->>'field', a.details->>'old', a.details->>'new' "
    "FROM audit_log a LEFT JOIN admin_users u ON CAST(u.id AS text) = a.actor "
    "WHERE a.action = 'admin_action' AND a.details->>'event' = 'policy_changed' AND a.created_at >= :start "
    "ORDER BY a.created_at DESC, a.id DESC LIMIT :limit"
)


class PolicyChangeReadDatabaseRepository(PolicyChangeReadRepository):
    """
    @class PolicyChangeReadDatabaseRepository
    @story US-TEN06-004
    @subtask ST-TEN06-004-BE-03
    In plain words: one read over the audit log; the tenant's own rows only, by row-level security.
    @dependencies AsyncSession
    Class RTM: US-TEN06-004 | ST-TEN06-004-BE-03 | C-TEN06-03 | A01 A09
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def since(self, start, limit):  # type: ignore[no-untyped-def]
        rows = (await self._session.execute(CHANGES, {"start": start, "limit": limit})).all()
        return [PolicyChange(r[0], r[1], str(r[2]), None if r[3] is None else str(r[3]), None if r[4] is None else str(r[4])) for r in rows]
