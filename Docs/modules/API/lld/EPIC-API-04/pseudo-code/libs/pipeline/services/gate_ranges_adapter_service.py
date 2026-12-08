"""
@file     libs/pipeline/services/gate_ranges_adapter_service.py
@module   Audit and logging
@description
  Protect gate-limit changes: platform range, roles and audit.
  In plain words: Protect gate-limit changes: platform range, roles and audit. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/pipeline/services/gate_ranges_adapter_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API04-004
@subtask  ST-API04-004-BE-02
@contract C-API04-04
"""

class GateRangesAdapterService:
    """
    @class GateRangesAdapterService
    @story US-API04-004
    @subtask ST-API04-004-BE-02
    @contract C-API04-04
    In plain words: Protect gate-limit changes: platform range, roles and audit.
    @dependencies AuditService.record, PresenceRangesPolicy.diff, PresenceRangesPolicy.validate
    Class RTM: US-API04-004 | ST-API04-004-BE-02 | C-API04-04
    """

    def validate_for_save(self):
        """
        @method GateRangesAdapterService.validate_for_save
        @story US-API04-004
        """
        # TODO: step 1: Call `PresenceRangesPolicy.validate`. (uses `PresenceRangesPolicy.validate`)
        # TODO: step 2: Map each violation to the range error of EPIC-TEN-06 (`PlatformLimitsPolicy`), field named. (uses `PresenceRangesPolicy.validate`)
        # TODO: step 3: Raise nothing else; the old value stays because nothing is saved. (uses `PresenceRangesPolicy.validate`)
        raise NotImplementedError

    def audit_detail(self):
        """
        @method GateRangesAdapterService.audit_detail
        @story US-API04-004
        """
        # TODO: step 1: Control (A09, AC-SEC-API-04-10): build the audit detail from `PresenceRangesPolicy.diff` (who, which limit, from which value to which). (uses `PresenceRangesPolicy.diff`, `AuditService.record`)
        # TODO: step 2: `policy_service.save` passes it to `AuditService.record` in the same transaction. (uses `PresenceRangesPolicy.diff`, `AuditService.record`)
        raise NotImplementedError

