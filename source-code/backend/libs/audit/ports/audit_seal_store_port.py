"""
@file     libs/audit/ports/audit_seal_store_port.py
@module   Audit and logging
@description
  Where the daily seal of the audit log is kept (DR-18); a store that the application role cannot rewrite.
  In plain words: read and write one sealed record per tenant and day.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-05
"""
import uuid
from datetime import date
from typing import Protocol


class AuditSealStorePort(Protocol):
    """
    @class AuditSealStorePort
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-05
    In plain words: `get` returns {"digest": str, "rows": [[id, row_mac], ...]} or None; `put` writes it once.
    @dependencies none
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-05 | no contract
    """

    async def get(self, tenant_id: uuid.UUID | None, day: date) -> dict | None: ...

    async def put(self, tenant_id: uuid.UUID | None, day: date, digest: str, rows: list[list]) -> None: ...
