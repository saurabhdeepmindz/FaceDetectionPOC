"""
@file     libs/audit/ports/audit_writer_port.py
@module   Audit and logging
@description
  What other code calls to write an audit entry.
  In plain words: one call, `record`, that every service uses to leave a trace of who did what.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/ports/audit_writer_port.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-01
"""
import uuid
from typing import Any, Protocol

from libs.audit.enums.audit_action_enum import AuditAction


class AuditWriterPort(Protocol):
    """
    @class AuditWriterPort
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-01
    In plain words: the call every service uses to write who, what, when and result to the audit log.
    @dependencies AuditAction
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-01 | no contract
    """

    async def record(
        self,
        actor: str | None,
        action: AuditAction,
        target: str | None,
        result: str,
        tenant_id: uuid.UUID | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        """Write one entry. Failure is raised to the caller; a refusal is never turned into an allow."""
        ...
