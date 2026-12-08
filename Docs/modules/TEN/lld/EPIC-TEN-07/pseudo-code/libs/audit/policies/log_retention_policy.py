"""
@file     libs/audit/policies/log_retention_policy.py
@module   Input handling
@description
  Read and filter the tenant's log (console route).
  In plain words: Read and filter the tenant's log (console route). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-07
@lld-file docs/modules/TEN/lld/EPIC-TEN-07/LLD-EPIC-TEN-07-audit-log-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-07/pseudo-code/libs/audit/policies/log_retention_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN07-002
@subtask  ST-TEN07-002-BE-04
@contract C-TEN07-01
"""

class LogRetentionPolicy:
    """
    @class LogRetentionPolicy
    @story US-TEN07-002
    @subtask ST-TEN07-002-BE-04
    @contract C-TEN07-01
    In plain words: Read and filter the tenant's log (console route).
    @dependencies none
    Class RTM: US-TEN07-002 | ST-TEN07-002-BE-04 | C-TEN07-01
    """

    def months(self):
        """
        @method LogRetentionPolicy.months
        @story US-TEN07-002
        """
        # TODO: steps of LogRetentionPolicy.months as the LLD slice describes them
        raise NotImplementedError

    def oldest_available(self):
        """
        @method LogRetentionPolicy.oldest_available
        @story US-TEN07-002
        """
        # TODO: steps of LogRetentionPolicy.oldest_available as the LLD slice describes them
        raise NotImplementedError

