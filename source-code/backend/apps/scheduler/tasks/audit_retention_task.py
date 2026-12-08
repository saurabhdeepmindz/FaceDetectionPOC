"""
@file     apps/scheduler/tasks/audit_retention_task.py
@module   Audit and logging
@description
  Nightly purge of audit rows older than the retention period.
  In plain words: deletes old audit rows after writing a checkpoint entry; a failure is raised.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/apps/scheduler/tasks/audit_retention_task.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-07
"""
from datetime import datetime

from libs.audit import AuditRetentionService
from libs.common import ClockService


class AuditRetentionTask:
    """
    @class AuditRetentionTask
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-07
    In plain words: nightly purge of audit rows older than the retention months.
    @dependencies AuditRetentionService, ClockService
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-07 | no contract
    """

    def __init__(self, retention: AuditRetentionService, clock: ClockService, months: int) -> None:
        self._retention, self._clock, self._months = retention, clock, months

    def cutoff(self) -> datetime:
        """The oldest moment that is kept: now minus the retention months."""
        return self._retention._months_before(self._clock.now_utc(), self._months)

    async def run(self) -> int:
        """
        @method AuditRetentionTask.run
        @story US-SEC01-018
        Purges rows older than the cut-off; returns the number deleted. Failures are raised to the scheduler.
        """
        return await self._retention.purge_before(self.cutoff())
