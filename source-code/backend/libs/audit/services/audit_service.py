"""
@file     libs/audit/services/audit_service.py
@module   Audit and logging
@description
  masks details, sets the row MAC (DR-18), appends.
  In plain words: writes one masked, signed entry per event; a failure is raised to the caller.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/services/audit_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018, US-SEC01-004
@subtask  ST-SEC01-018-BE-03
"""

import uuid
from typing import Any

from libs.audit.enums.audit_action_enum import AuditAction
from libs.audit.models.audit_log_model import AuditLogModel
from libs.audit.repositories.audit_log.contract import AuditLogRepository
from libs.audit.services.audit_chain_service import AuditChainService
from libs.common import ClockService, SensitiveFieldPolicy


class AuditService:
    """
    @class AuditService
    @story US-SEC01-018, US-SEC01-004
    @subtask ST-SEC01-018-BE-03
    @owasp A09 AC-SEC-PLT-04
    @owasp A09 AC-SEC-PLT-47
    In plain words: masks details, sets the row MAC, appends. Implements AuditWriterPort.
    @dependencies AuditChainService.link, AuditLogRepository.append, ClockService.now_utc, SensitiveFieldPolicy.strip
    Class RTM: US-SEC01-018, US-SEC01-004 | ST-SEC01-018-BE-03 | no contract | A09 AC-SEC-PLT-04; A09 AC-SEC-PLT-47
    """

    def __init__(self, repo: AuditLogRepository, chain: AuditChainService, clock: ClockService,
                 policy: SensitiveFieldPolicy | None = None) -> None:
        self._repo, self._chain, self._clock = repo, chain, clock
        self._policy = policy or SensitiveFieldPolicy()

    async def record(
        self,
        actor: str | None,
        action: AuditAction,
        target: str | None,
        result: str,
        tenant_id: uuid.UUID | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        """
        @method AuditService.record
        @story US-SEC01-018, US-SEC01-004
        Masks `details`, takes the time from the clock (UTC), sets the row MAC and appends one row.
        A store failure is raised; the caller must not turn a refusal into an allow.
        """
        entry = AuditLogModel(
            tenant_id=tenant_id, actor=actor, action=AuditAction(action).value, target=target, result=result,
            details=self._policy.strip(dict(details or {})), created_at=self._clock.now_utc(), row_mac="")
        entry.row_mac = self._chain.link(None, entry)
        await self._repo.append(entry)
