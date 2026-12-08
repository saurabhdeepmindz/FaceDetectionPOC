"""
@file     libs/audit/services/audit_retention_service.py
@module   Audit and logging
@description
  writes a checkpoint entry first;  is the test stand-in.
  In plain words: writes a checkpoint entry first;  is the test stand-in. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/services/audit_retention_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-06
"""

class AuditRetentionService:
    """
    @class AuditRetentionService
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-06
    In plain words: part of writes a checkpoint entry first;  is the test stand-in.
    @dependencies AuditLogRepository.delete_before
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-06 | no contract
    """

    def purge_before(self, cutoff):
        """
        @method AuditRetentionService.purge_before
        @story US-SEC01-018
        """
        # TODO: step 1: Write a checkpoint entry that holds the hash of the last entry kept; then delete older rows with the retention role only (uses `AuditLogRepository.delete_before`)
        raise NotImplementedError

class InMemoryAuditWriter:
    """
    @class InMemoryAuditWriter
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-06
    In plain words: part of writes a checkpoint entry first;  is the test stand-in.
    @dependencies none
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-06 | no contract
    """

    def run(self):
        """
        @method InMemoryAuditWriter.run
        @story US-SEC01-018
        """
        # TODO: steps of InMemoryAuditWriter.run as the LLD slice describes them
        raise NotImplementedError

