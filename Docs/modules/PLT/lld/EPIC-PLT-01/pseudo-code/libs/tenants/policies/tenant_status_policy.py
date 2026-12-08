"""
@file     libs/tenants/policies/tenant_status_policy.py
@module   Session and credentials
@description
  Every status change follows the allowed steps and is recorded once.
  In plain words: Every status change follows the allowed steps and is recorded once. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/policies/tenant_status_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-006
@subtask  ST-PLT01-006-BE-01
"""

class TenantStatusPolicy:
    """
    @class TenantStatusPolicy
    @story US-PLT01-006
    @subtask ST-PLT01-006-BE-01
    @owasp A04 AC-SEC-PLT-04-02
    In plain words: Every status change follows the allowed steps and is recorded once.
    @dependencies none
    Class RTM: US-PLT01-006 | ST-PLT01-006-BE-01 | no contract | A04 AC-SEC-PLT-04-02
    """

    def is_allowed(self):
        """
        @method TenantStatusPolicy.is_allowed
        @story US-PLT01-006
        """
        # TODO: Only the three allowed status steps are possible; an Offboarded tenant cannot be changed
        raise NotImplementedError

    def allowed_steps(self):
        """
        @method TenantStatusPolicy.allowed_steps
        @story US-PLT01-006
        """
        # TODO: Only the three allowed status steps are possible; an Offboarded tenant cannot be changed
        raise NotImplementedError

    def writes_allowed(self):
        """
        @method TenantStatusPolicy.writes_allowed
        @story US-PLT01-006
        """
        # TODO: Only the three allowed status steps are possible; an Offboarded tenant cannot be changed
        raise NotImplementedError

