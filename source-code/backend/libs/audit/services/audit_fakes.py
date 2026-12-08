"""
@file     libs/audit/services/audit_fakes.py
@module   Audit and logging
@description
  Test stand-in of the audit writer: keeps entries in a list; can be told to fail.
  In plain words: services under test write here instead of to the database.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/services/audit_fakes.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-06
"""
import uuid
from typing import Any

from libs.audit.enums.audit_action_enum import AuditAction


class InMemoryAuditWriter:
    """
    @class InMemoryAuditWriter
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-06
    In plain words: an AuditWriterPort that records into `entries`; `fail=True` makes `record` raise.
    @dependencies AuditAction
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-06 | no contract
    """

    def __init__(self, fail: bool = False) -> None:
        self.entries: list[dict[str, Any]] = []
        self.fail = fail

    async def record(
        self,
        actor: str | None,
        action: AuditAction,
        target: str | None,
        result: str,
        tenant_id: uuid.UUID | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        if self.fail:
            raise ConnectionError("audit store unavailable")
        self.entries.append({"actor": actor, "action": action, "target": target, "result": result,
                             "tenant_id": tenant_id, "details": dict(details or {})})
