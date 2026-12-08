"""
@file     libs/audit/ports/audit_writer_port.py
@module   Audit and logging
@description
  members (sign-in, refusal, lock, unlock, role change, key create or revoke, admin action).
  In plain words: members (sign-in, refusal, lock, unlock, role change, key create or revoke, admin action). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/ports/audit_writer_port.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-01
"""

class AuditWriterPort:
    """
    @class AuditWriterPort
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-01
    In plain words: members (sign-in, refusal, lock, unlock, role change, key create or revoke, admin action).
    @dependencies none
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-01 | no contract
    """

    def record(self):
        """
        @method AuditWriterPort.record
        @story US-SEC01-018
        """
        # TODO: steps of AuditWriterPort.record as the LLD slice describes them
        raise NotImplementedError

