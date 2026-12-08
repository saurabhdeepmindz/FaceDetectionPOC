"""
@file     apps/control_panel/commands/verify_audit_chain_command.py
@module   Audit and logging
@description
  On-demand check of the audit log for one tenant and period.
  In plain words: an operator asks whether any audit entry was changed or removed in a period.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/control_panel/commands/verify_audit_chain_command.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-07
"""
import uuid
from datetime import datetime

from libs.audit import AuditVerifyService
from libs.observability import MetricsService


class VerifyAuditChainCommand:
    """
    @class VerifyAuditChainCommand
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-07
    In plain words: on demand check of one tenant and period; a break raises the alert counter.
    @dependencies AuditVerifyService, MetricsService
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-07 | no contract
    """

    def __init__(self, verify: AuditVerifyService, metrics: MetricsService) -> None:
        self._verify, self._metrics = verify, metrics

    async def run(self, tenant_id: uuid.UUID | None, start: datetime, end: datetime) -> dict | None:
        """
        @method VerifyAuditChainCommand.run
        @story US-SEC01-018
        Returns None when the period is intact, or {"entry_id", "reason"} of the first broken entry.
        """
        found = await self._verify.verify_chain(tenant_id, start, end)
        if found is not None:
            self._metrics.count_audit_chain_broken()
        return found
