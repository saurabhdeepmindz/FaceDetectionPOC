"""
@file     libs/audit/services/audit_retention_service.py
@module   Audit and logging
@description
  Retention purge of the audit log: checkpoint entry first, then delete rows older than the cut-off.
  In plain words: the only code path that deletes audit rows; never younger than the retention period.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/services/audit_retention_service.py
@lld-synced v0.1
@status   built
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-06
"""
from datetime import datetime

from config.security_settings import SecuritySettings
from libs.audit.enums.audit_action_enum import AuditAction
from libs.audit.ports.audit_writer_port import AuditWriterPort
from libs.audit.repositories.audit_log.contract import AuditLogRepository
from libs.common import ClockService


class AuditRetentionService:
    """
    @class AuditRetentionService
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-06
    @owasp A08 AC-SEC-PLT-45
    In plain words: part of writes a checkpoint entry first; InMemoryAuditWriter is the test stand-in.
    @dependencies AuditLogRepository.delete_before, AuditWriterPort, ClockService, SecuritySettings
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-06 | no contract | A08 AC-SEC-PLT-45
    """

    def __init__(self, repo: AuditLogRepository, writer: AuditWriterPort, clock: ClockService,
                 settings: SecuritySettings) -> None:
        self._repo, self._writer, self._clock = repo, writer, clock
        self._months = settings.audit_retention_months

    async def purge_before(self, cutoff: datetime) -> int:
        """
        @method AuditRetentionService.purge_before
        @story US-SEC01-018
        Writes the checkpoint entry (cut-off and time), then deletes older rows with the retention role.
        Returns the number deleted. A cut-off younger than the retention period is refused; a checkpoint
        failure stops the purge.
        """
        if cutoff.tzinfo is None:
            raise ValueError("the cut-off must carry a timezone")
        now = self._clock.now_utc()
        if cutoff > self._months_before(now, self._months):
            raise ValueError("the cut-off is inside the retention period")
        await self._writer.record(
            "retention-job", AuditAction.ADMIN_ACTION, "audit_retention", "success", None,
            {"cutoff": cutoff.isoformat(), "at": now.isoformat()})
        return await self._repo.delete_before(cutoff)

    @staticmethod
    def _months_before(moment: datetime, months: int) -> datetime:
        index = moment.year * 12 + moment.month - 1 - months
        year, month = divmod(index, 12)
        last_day = (datetime(year + (month + 1) // 12, (month + 1) % 12 + 1, 1, tzinfo=moment.tzinfo)
                    - datetime(year, month + 1, 1, tzinfo=moment.tzinfo)).days
        return moment.replace(year=year, month=month + 1, day=min(moment.day, last_day))
