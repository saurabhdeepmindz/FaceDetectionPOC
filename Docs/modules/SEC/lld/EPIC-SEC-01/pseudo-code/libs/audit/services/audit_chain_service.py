"""
@file     libs/audit/services/audit_chain_service.py
@module   Audit and logging
@description
  HMAC-SHA256 over a canonical form.
  In plain words: HMAC-SHA256 over a canonical form. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/services/audit_chain_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-018
@subtask  ST-SEC01-018-BE-04
"""

class AuditChainService:
    """
    @class AuditChainService
    @story US-SEC01-018
    @subtask ST-SEC01-018-BE-04
    In plain words: HMAC-SHA256 over a canonical form.
    @dependencies SecuritySettings
    Class RTM: US-SEC01-018 | ST-SEC01-018-BE-04 | no contract
    """

    def link(self, previous_hash, entry):
        """
        @method AuditChainService.link
        @story US-SEC01-018
        """
        # TODO: step 1: HMAC-SHA256 over a canonical form (id, tenant, actor, action, target, result, time, details, previous hash); key from settings (uses `SecuritySettings`)
        raise NotImplementedError

