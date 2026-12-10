"""
@file     libs/audit/repositories/platform_audit_read/database.py
@module   Audit
@description
  PostgreSQL read of the platform administrator actions (bound parameters only).
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT04-007
@subtask  ST-PLT04-007-BE-05
@contract C-PLT04-07
@owasp   A01 A09 AC-SEC-PLT-08-01
"""
from typing import Any

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.audit.repositories.platform_audit_read.contract import (
    PlatformAuditEntry,
    PlatformAuditReadRepository,
)

ENTRIES = text(
    "SELECT a.id, a.created_at, u.username, a.action, a.details->>'event', t.username, a.target, a.result, a.tenant_id "
    "FROM audit_log a JOIN admin_users u ON a.actor = CAST(u.id AS text) AND u.role_code IN ('10001', '10002') "
    "LEFT JOIN admin_users t ON a.target = CAST(t.id AS text) "
    "WHERE a.created_at >= :start AND a.created_at < :end AND (CAST(:before AS bigint) IS NULL OR a.id < :before) "
    "ORDER BY a.id DESC LIMIT :limit"
)


class PlatformAuditReadDatabaseRepository(PlatformAuditReadRepository):
    """
    @class PlatformAuditReadDatabaseRepository
    @story US-PLT04-007
    @subtask ST-PLT04-007-BE-05
    In plain words: the PostgreSQL version; it reads audit_log joined to the account table for the names.
    @dependencies PlatformAuditReadRepository
    Class RTM: US-PLT04-007 | ST-PLT04-007-BE-05 | C-PLT04-07
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def entries(self, start: Any, end: Any, before_id: int | None, limit: int) -> list[PlatformAuditEntry]:
        rows = (await self._session.execute(ENTRIES, {"start": start, "end": end, "before": before_id, "limit": limit})).all()
        return [PlatformAuditEntry(int(r[0]), r[1], str(r[2]), str(r[3]), r[4], r[5], r[6], str(r[7]), r[8]) for r in rows]
