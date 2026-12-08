"""
@file     libs/audit/models/audit_log_model.py
@module   Audit and logging
@description
  Audit and logging: audit writer, events and tamper detection.
  In plain words: Audit and logging: audit writer, events and tamper detection. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/models/audit_log_model.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-02
"""

class AuditLogModel:
    """
    @class AuditLogModel
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-02
    In plain words: part of Audit and logging: audit writer, events and tamper detection.
    @dependencies none
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-02 | no contract
    """

    def append(self, entry):
        """
        @method AuditLogModel.append
        @story US-SEC01-018
        """
        # TODO: steps of AuditLogModel.append as the LLD slice describes them
        raise NotImplementedError

    def range(self, tenant, a, b):
        """
        @method AuditLogModel.range
        @story US-SEC01-018
        """
        # TODO: steps of AuditLogModel.range as the LLD slice describes them
        raise NotImplementedError

    def delete_before(self, cutoff):
        """
        @method AuditLogModel.delete_before
        @story US-SEC01-018
        """
        # TODO: steps of AuditLogModel.delete_before as the LLD slice describes them
        raise NotImplementedError

class AuditLogRepository:
    """
    @class AuditLogRepository
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-02
    In plain words: part of Audit and logging: audit writer, events and tamper detection.
    @dependencies none
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-02 | no contract
    """

    def run(self):
        """
        @method AuditLogRepository.run
        @story US-SEC01-018
        """
        # TODO: steps of AuditLogRepository.run as the LLD slice describes them
        raise NotImplementedError

