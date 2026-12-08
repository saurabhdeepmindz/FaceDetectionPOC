"""
@file     libs/audit/services/audit_store_fakes.py
@module   Audit and logging
@description
  In-memory stand-ins of the audit table and the seal store, for unit and security tests (no database).
  In plain words: a list of entries and a dict of seals that behave like the real stores.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-05
"""
import uuid
from datetime import date, datetime

from libs.audit.models.audit_log_model import AuditLogModel
from libs.audit.repositories.audit_log.contract import AuditLogRepository


class MemoryAuditRepository(AuditLogRepository):
    """
    @class MemoryAuditRepository
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-05
    In plain words: the audit table in a list; `retention=True` is the only way to delete.
    @dependencies AuditLogRepository
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-05 | no contract
    """

    def __init__(self, retention: bool = False) -> None:
        self.rows: list[AuditLogModel] = []
        self._retention = retention
        self._next = 1

    async def append(self, entry: AuditLogModel) -> AuditLogModel:
        entry.id = self._next
        self._next += 1
        self.rows.append(entry)
        return entry

    async def range(self, tenant: uuid.UUID | None, start: datetime, end: datetime) -> list[AuditLogModel]:
        hits = [r for r in self.rows if r.tenant_id == tenant and start <= r.created_at < end]
        return sorted(hits, key=lambda r: (r.created_at, r.id))

    async def delete_before(self, cutoff: datetime) -> int:
        if not self._retention:
            raise PermissionError("only the retention role may delete audit rows")
        keep = [r for r in self.rows if r.created_at >= cutoff]
        removed, self.rows = len(self.rows) - len(keep), keep
        return removed


class MemorySealStore:
    """
    @class MemorySealStore
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-05
    In plain words: seals in a dict; a second write for the same tenant and day is refused.
    @dependencies none
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-05 | no contract
    """

    def __init__(self) -> None:
        self.seals: dict[tuple, dict] = {}

    async def get(self, tenant_id: uuid.UUID | None, day: date) -> dict | None:
        return self.seals.get((tenant_id, day))

    async def put(self, tenant_id: uuid.UUID | None, day: date, digest: str, rows: list[list]) -> None:
        if (tenant_id, day) in self.seals:
            raise PermissionError("a sealed day cannot be sealed again")
        self.seals[(tenant_id, day)] = {"digest": digest, "rows": rows}
