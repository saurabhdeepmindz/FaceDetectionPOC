"""
@file     libs/audit/repositories/platform_audit_read/contract.py
@module   Audit
@description
  The contract of the read of platform administrator actions: newest first, in a window, one page at a time.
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
import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class PlatformAuditEntry:
    """One recorded action of a platform administrator, with the names the account table knows."""

    entry_id: int
    at: datetime
    actor_name: str
    action: str
    event: str | None
    target_name: str | None
    target: str | None
    result: str
    tenant_id: uuid.UUID | None


class PlatformAuditReadRepository(ABC):
    """
    @class PlatformAuditReadRepository
    @story US-PLT04-007
    @subtask ST-PLT04-007-BE-05
    In plain words: read-only; only rows whose actor is a platform account are returned; there is no write, change or delete here.
    @dependencies none
    Class RTM: US-PLT04-007 | ST-PLT04-007-BE-05 | C-PLT04-07
    """

    @abstractmethod
    async def entries(self, start: datetime, end: datetime, before_id: int | None, limit: int) -> list[PlatformAuditEntry]:
        """Entries in [start, end), newest first, with id below `before_id` when given, at most `limit`."""
