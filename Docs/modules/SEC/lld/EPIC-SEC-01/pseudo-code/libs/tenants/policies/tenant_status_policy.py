"""
@file     libs/tenants/policies/tenant_status_policy.py
@module   Input handling
@description
  (active, suspended, offboarded).
  In plain words: (active, suspended, offboarded). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/tenants/policies/tenant_status_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-SEC01-009
@subtask  ST-SEC01-009-BE-02
"""

class TenantStatusPolicy:
    """
    @class TenantStatusPolicy
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-02
    In plain words: (active, suspended, offboarded).
    @dependencies none
    Class RTM: US-SEC01-009 | ST-SEC01-009-BE-02 | no contract
    """

    def assert_allowed(self, current, target):
        """
        @method TenantStatusPolicy.assert_allowed
        @story US-SEC01-009
        """
        # TODO: steps of TenantStatusPolicy.assert_allowed as the LLD slice describes them
        raise NotImplementedError

