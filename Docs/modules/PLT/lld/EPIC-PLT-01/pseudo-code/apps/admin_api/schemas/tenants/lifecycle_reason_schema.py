"""
@file     apps/admin_api/schemas/tenants/lifecycle_reason_schema.py
@module   Session and credentials
@description
  Platform administrator suspends and reactivates a tenant with a reason.
  In plain words: Platform administrator suspends and reactivates a tenant with a reason. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/apps/admin_api/schemas/tenants/lifecycle_reason_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-004
@subtask  ST-PLT01-004-BE-02
@contract C-PLT01-03, C-PLT01-04
"""

class LifecycleReasonSchema:
    """
    @class LifecycleReasonSchema
    @story US-PLT01-004
    @subtask ST-PLT01-004-BE-02
    @contract C-PLT01-03, C-PLT01-04
    @owasp A03 AC-SEC-PLT-04-08
    In plain words: Platform administrator suspends and reactivates a tenant with a reason.
    @dependencies none
    Class RTM: US-PLT01-004 | ST-PLT01-004-BE-02 | C-PLT01-03, C-PLT01-04 | A03 AC-SEC-PLT-04-08
    """

    def validate_reason(self):
        """
        @method LifecycleReasonSchema.validate_reason
        @story US-PLT01-004
        """
        # TODO: A reason with markup, quotes or a very long text is refused when empty or over-long and is shown only as text
        raise NotImplementedError

