"""
@file     libs/audit/enums/audit_action_enum.py
@module   Audit and logging
@description
  members (sign-in, refusal, lock, unlock, role change, key create or revoke, admin action).
  In plain words: members (sign-in, refusal, lock, unlock, role change, key create or revoke, admin action). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/enums/audit_action_enum.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-01
"""

class AuditAction:
    """
    @class AuditAction
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-01
    In plain words: members (sign-in, refusal, lock, unlock, role change, key create or revoke, admin action).
    @dependencies none
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-01 | no contract
    """

    def run(self):
        """
        @method AuditAction.run
        @story US-SEC01-018
        """
        # TODO: steps of AuditAction.run as the LLD slice describes them
        raise NotImplementedError

