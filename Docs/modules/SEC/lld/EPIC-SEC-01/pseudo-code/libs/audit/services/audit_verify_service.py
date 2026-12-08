"""
@file     libs/audit/services/audit_verify_service.py
@module   Audit and logging
@description
  returns the first broken entry, or none.
  In plain words: returns the first broken entry, or none. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/services/audit_verify_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-05
"""

class AuditVerifyService:
    """
    @class AuditVerifyService
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-05
    @owasp A08 AC-SEC-PLT-45
    In plain words: returns the first broken entry, or none.
    @dependencies AuditLogRepository.range
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-05 | no contract | A08 AC-SEC-PLT-45
    """

    def verify_chain(self, tenant_id, start, end):
        """
        @method AuditVerifyService.verify_chain
        @story US-SEC01-018
        """
        # TODO: step 1: Read a range in order, recompute each hash, report the first entry that does not match or is missing (uses `AuditLogRepository.range`)
        raise NotImplementedError

