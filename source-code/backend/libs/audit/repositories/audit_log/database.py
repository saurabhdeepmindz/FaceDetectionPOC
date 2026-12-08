"""
@file     libs/audit/repositories/audit_log/database.py
@module   Audit and logging
@description
  Database code of the audit log store (bound parameters only).
  In plain words: reads and appends rows of audit_log; deleting is for the retention role only.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/repositories/audit_log/database.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-02
"""
import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import delete, select, text
from sqlalchemy.ext.asyncio import AsyncSession

from libs.audit.models.audit_log_model import AuditLogModel
from libs.audit.repositories.audit_log.contract import AuditLogRepository

M = AuditLogModel


class AuditLogDatabaseRepository(AuditLogRepository):
    """
    @class AuditLogDatabaseRepository
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-02
    In plain words: the PostgreSQL version of the audit store; `retention=True` only for the retention job.
    @dependencies AuditLogModel, AuditLogRepository
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-02 | no contract
    """

    def __init__(self, session: AsyncSession, retention: bool = False) -> None:
        self._session = session
        self._retention = retention

    async def append(self, entry: AuditLogModel) -> AuditLogModel:
        self._session.add(entry)
        await self._session.flush()
        return entry

    async def range(self, tenant: uuid.UUID | None, start: datetime, end: datetime) -> list[AuditLogModel]:
        scope = M.tenant_id.is_(None) if tenant is None else M.tenant_id == tenant
        stmt = select(M).where(scope, M.created_at >= start, M.created_at < end).order_by(M.created_at, M.id)
        return list((await self._session.execute(stmt)).scalars().all())

    async def delete_before(self, cutoff: datetime) -> int:
        if not self._retention:
            raise PermissionError("only the retention role may delete audit rows")
        result: Any = await self._session.execute(delete(M).where(M.created_at < cutoff))
        return result.rowcount


class _PresetIdRepository(AuditLogDatabaseRepository):
    """Takes the row number from the sequence first, so the insert needs no RETURNING (which would also need the right to read a tenant-less row)."""

    async def append(self, entry: AuditLogModel) -> AuditLogModel:
        entry.id = (await self._session.execute(text("SELECT nextval('audit_log_id_seq')"))).scalar_one()
        return await super().append(entry)


class SessionAuditWriter:
    """
    @class SessionAuditWriter
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-02
    In plain words: AuditWriterPort for the request path: each `record` opens its own transaction, binds the tenant for row-level security,
    writes the entry through AuditService (masked, MAC set) and commits. A failure is raised, so a refusal is never turned into an allow.
    @dependencies async session factory, AuditChainService, ClockService
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-02 | no contract
    """

    def __init__(self, session_factory, chain, clock) -> None:
        self._factory, self._chain, self._clock = session_factory, chain, clock

    async def record(self, actor, action, target, result, tenant_id=None, details=None) -> None:
        from libs.audit.services.audit_service import AuditService

        async with self._factory() as session, session.begin():
            if tenant_id is not None:
                await session.execute(text("SELECT set_config('app.tenant_id', :t, true)"), {"t": str(tenant_id)})
            await AuditService(_PresetIdRepository(session), self._chain, self._clock).record(actor, action, target, result, tenant_id, details)
