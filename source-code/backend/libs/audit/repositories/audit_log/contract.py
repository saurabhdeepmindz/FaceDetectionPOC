"""
@file     libs/audit/repositories/audit_log/contract.py
@module   Audit and logging
@description
  Contract of the audit log store.
  In plain words: append, read a range, and (retention role only) delete old rows; no update.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/repositories/audit_log/contract.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-02
"""
import uuid
from abc import ABC, abstractmethod
from datetime import datetime

from libs.audit.models.audit_log_model import AuditLogModel


class AuditLogRepository(ABC):
    """
    @class AuditLogRepository
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-02
    In plain words: the contract of the audit table; there is no update method on purpose.
    @dependencies AuditLogModel
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-02 | no contract
    """

    @abstractmethod
    async def append(self, entry: AuditLogModel) -> AuditLogModel:
        """Add one entry (the row MAC is already set by the caller)."""

    @abstractmethod
    async def range(self, tenant: uuid.UUID | None, start: datetime, end: datetime) -> list[AuditLogModel]:
        """Entries of one tenant (None = platform) from `start` up to but not including `end`, oldest first."""

    @abstractmethod
    async def delete_before(self, cutoff: datetime) -> int:
        """Delete entries older than `cutoff`; only a repository built for the retention role may do it."""
