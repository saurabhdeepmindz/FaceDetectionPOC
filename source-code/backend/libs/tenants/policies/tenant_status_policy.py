"""
@file     libs/tenants/policies/tenant_status_policy.py
@module   Input handling
@description
  Status table of a tenant (active, suspended, offboarded) and the transition check.
  In plain words: a tenant may be suspended and reactivated, or offboarded; offboarded is final.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/tenants/policies/tenant_status_policy.py
@lld-synced v0.1
@status   built
@story    US-SEC01-009
@subtask  ST-SEC01-009-BE-02
"""
from libs.common import ConflictException


class TenantStatusPolicy:
    """
    @class TenantStatusPolicy
    @story US-SEC01-009
    @subtask ST-SEC01-009-BE-02
    In plain words: (active, suspended, offboarded); offboarded is final (LLD decision 11, EPIC-PLT-01 confirms).
    @dependencies ConflictException
    Class RTM: US-SEC01-009 | ST-SEC01-009-BE-02 | no contract
    """

    TRANSITIONS: frozenset[tuple[str, str]] = frozenset(
        {
            ("active", "suspended"),
            ("suspended", "active"),
            ("active", "offboarded"),
            ("suspended", "offboarded"),
        }
    )

    def assert_allowed(self, current: str, target: str) -> None:
        """
        @method TenantStatusPolicy.assert_allowed
        @story US-SEC01-009
        Allows only a pair in TRANSITIONS; any other pair raises ConflictException and the status stays.
        """
        if (current, target) not in self.TRANSITIONS:
            raise ConflictException()
