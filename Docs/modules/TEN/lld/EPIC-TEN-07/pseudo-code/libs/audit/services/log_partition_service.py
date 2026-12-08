"""
@file     libs/audit/services/log_partition_service.py
@module   Configuration and delivery
@description
  Remove entries older than the retention period.
  In plain words: Remove entries older than the retention period. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@lld-file docs/modules/TEN/lld/EPIC-TEN-07/LLD-EPIC-TEN-07-audit-log-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-07/pseudo-code/libs/audit/services/log_partition_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN07-006
@subtask  ST-TEN07-006-BE-04
@contract C-TEN07-06
"""

class LogPartitionService:
    """
    @class LogPartitionService
    @story US-TEN07-006
    @subtask ST-TEN07-006-BE-04
    @contract C-TEN07-06
    @owasp A08 AC-SEC-TEN-14-14
    In plain words: Remove entries older than the retention period.
    @dependencies AuditService.record, LogPartitionRepository.drop_partition, LogPartitionRepository.list_partitions, LogRetentionPolicy.months, LogRetentionPolicy.oldest_available, LogRetentionTask.run
    Class RTM: US-TEN07-006 | ST-TEN07-006-BE-04 | C-TEN07-06 | A08 AC-SEC-TEN-14-14
    """

    def ensure_ahead(self):
        """
        @method LogPartitionService.ensure_ahead
        @story US-TEN07-006
        """
        # TODO: Only the retention job removes entries
        raise NotImplementedError

    def drop_expired(self):
        """
        @method LogPartitionService.drop_expired
        @story US-TEN07-006
        """
        # TODO: step 1: Read the period (3 months; on premise the configured value, start value 3 months, open point 2) (uses `LogRetentionPolicy.months`)
        # TODO: step 2: List the partitions of `verification_logs` (uses `LogPartitionRepository.list_partitions`)
        # TODO: step 3: A partition is dropped only when its whole month is older than the period (uses `LogRetentionPolicy.oldest_available`)
        # TODO: step 4: Drop each one as the retention role; the application role cannot (uses `LogPartitionRepository.drop_partition`)
        # TODO: step 5: Record the number removed in the job log and one audit entry (A09) (uses `AuditService.record`)
        # TODO: step 6: On any failure raise `LogJobFailedException`; the scheduler alerts the named owner; nothing is retried in a way that could drop a wrong partition (uses `LogRetentionTask.run`)
        raise NotImplementedError

