"""
@file     libs/audit/services/audit_service.py
@module   Audit and logging
@description
  masks details, chains, appends.
  In plain words: masks details, chains, appends. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/audit/services/audit_service.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-018, US-SEC01-004
@subtask  ST-SEC01-018-BE-03
"""

class AuditService:
    """
    @class AuditService
    @story US-SEC01-018, US-SEC01-004
    @subtask ST-SEC01-018-BE-03
    @owasp A09 AC-SEC-PLT-04
    @owasp A09 AC-SEC-PLT-47
    In plain words: masks details, chains, appends.
    @dependencies AuditChainService.link, AuditLogRepository.append, ClockService.now_utc, UnitOfWorkService.run
    Class RTM: US-SEC01-018, US-SEC01-004 | ST-SEC01-018-BE-03 | no contract | A09 AC-SEC-PLT-04; A09 AC-SEC-PLT-47
    """

    def record(self, actor, action, target, result, tenant_id, details):
        """
        @method AuditService.record
        @story US-SEC01-018, US-SEC01-004
        """
        # TODO: step 1: Mask `details` with `SensitiveFieldPolicy.strip`; time is UTC from the clock (uses `ClockService.now_utc`)
        # TODO: step 2: Lock the tenant's chain head, link the entry to the previous hash, append, move the head (uses `AuditChainService.link`, `AuditLogRepository.append`)
        # TODO: step 3: One unit of work with the head update; a failure raises and is handled by the caller (refusals are never turned into allows) (uses `UnitOfWorkService.run`)
        raise NotImplementedError

