"""
@file     libs/audit/repositories/log_partition/contract.py
@module   Configuration and delivery
@description
  Remove entries older than the retention period.
  In plain words: Remove entries older than the retention period. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@lld-file docs/modules/TEN/lld/EPIC-TEN-07/LLD-EPIC-TEN-07-audit-log-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-07/pseudo-code/libs/audit/repositories/log_partition/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN07-006
@subtask  ST-TEN07-006-BE-01
@contract C-TEN07-06
"""

class LogPartitionRepository:
    """
    @class LogPartitionRepository
    @story US-TEN07-006
    @subtask ST-TEN07-006-BE-01
    @contract C-TEN07-06
    In plain words: Remove entries older than the retention period.
    @dependencies none
    Class RTM: US-TEN07-006 | ST-TEN07-006-BE-01 | C-TEN07-06
    """

    def list_partitions(self):
        """
        @method LogPartitionRepository.list_partitions
        @story US-TEN07-006
        """
        # TODO: steps of LogPartitionRepository.list_partitions as the LLD slice describes them
        raise NotImplementedError

    def create_partition(self):
        """
        @method LogPartitionRepository.create_partition
        @story US-TEN07-006
        """
        # TODO: steps of LogPartitionRepository.create_partition as the LLD slice describes them
        raise NotImplementedError

    def drop_partition(self):
        """
        @method LogPartitionRepository.drop_partition
        @story US-TEN07-006
        """
        # TODO: steps of LogPartitionRepository.drop_partition as the LLD slice describes them
        raise NotImplementedError

