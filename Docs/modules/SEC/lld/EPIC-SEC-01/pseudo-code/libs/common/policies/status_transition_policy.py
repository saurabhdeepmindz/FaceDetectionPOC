"""
@file     libs/common/policies/status_transition_policy.py
@module   Input handling
@description
  table-driven; refuses with.
  In plain words: table-driven; refuses with. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/policies/status_transition_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-009
@subtask  ST-SEC01-009-BE-01
@contract C-SEC01-01
"""

class StatusTransitionPolicy:
    """
    @class StatusTransitionPolicy
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-01
    @contract C-SEC01-01
    @owasp A04 AC-SEC-PLT-19
    In plain words: table-driven; refuses with.
    @dependencies KeyStatusPolicy, TenantStatusPolicy
    Class RTM: US-SEC01-009 | ST-SEC01-009-BE-01 | C-SEC01-01 | A04 AC-SEC-PLT-19
    """

    def assert_allowed(self, current, target):
        """
        @method StatusTransitionPolicy.assert_allowed
        @story US-SEC01-009
        """
        # TODO: step 1: Look up `(current, target)` in the table; a pair not in it raises `ConflictException` and the status stays (uses `TenantStatusPolicy`, `KeyStatusPolicy`)
        raise NotImplementedError

