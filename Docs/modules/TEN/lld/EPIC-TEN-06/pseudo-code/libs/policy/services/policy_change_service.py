"""
@file     libs/policy/services/policy_change_service.py
@module   Input handling
@description
  Record every policy change with who, when, old and new value.
  In plain words: Record every policy change with who, when, old and new value. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@lld-file docs/modules/TEN/lld/EPIC-TEN-06/LLD-EPIC-TEN-06-match-strictness-and-policy-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-06/pseudo-code/libs/policy/services/policy_change_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN06-004
@subtask  ST-TEN06-004-BE-01
@contract C-TEN06-03
"""

class PolicyChangeService:
    """
    @class PolicyChangeService
    @story US-TEN06-004
    @subtask ST-TEN06-004-BE-01
    @contract C-TEN06-03
    @owasp A09 AC-SEC-TEN-13-09
    @owasp A09 AC-SEC-TEN-13-09
    In plain words: Record every policy change with who, when, old and new value.
    @dependencies AuditService
    Class RTM: US-TEN06-004 | ST-TEN06-004-BE-01 | C-TEN06-03 | A09 AC-SEC-TEN-13-09; A09 AC-SEC-TEN-13-09
    """

    def diff(self):
        """
        @method PolicyChangeService.diff
        @story US-TEN06-004
        """
        # TODO: step 1: 1 Compare each new value to the stored one. 2 Return the list of (field, old, new). Empty list means no change.
        raise NotImplementedError

    def build_records(self):
        """
        @method PolicyChangeService.build_records
        @story US-TEN06-004
        """
        # TODO: Saved change: who, when, source address, old and new value written; no edit or delete by a tenant user or the application
        raise NotImplementedError

    def record(self):
        """
        @method PolicyChangeService.record
        @story US-TEN06-004
        """
        # TODO: step 1: 1 Build one record per change: actor, tenant, action `policy.change`, target `policy:<field>`, detail old and new, source address (C-TEN06-03). 2 `AuditService.record` in the same unit of work. 3 Return who and when for the reply. (uses `AuditService`)
        raise NotImplementedError

    def record_refusal(self):
        """
        @method PolicyChangeService.record_refusal
        @story US-TEN06-004
        """
        # TODO: step 1: 1 Build one record with action `policy.change.refused`, reason code, the value sent. 2 Write it (own transaction, so the refusal is kept after the rollback). (uses `AuditService`)
        raise NotImplementedError

