"""
@file     apps/admin_api/schemas/tenants/offboard_request_schema.py
@module   Audit and logging
@description
  Platform administrator offboards a tenant after a confirmation.
  In plain words: Platform administrator offboards a tenant after a confirmation. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/apps/admin_api/schemas/tenants/offboard_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-005
@subtask  ST-PLT01-005-BE-02
@contract C-PLT01-05
"""

class OffboardRequestSchema:
    """
    @class OffboardRequestSchema
    @story US-PLT01-005
    @subtask ST-PLT01-005-BE-02
    @contract C-PLT01-05
    @owasp A04 AC-SEC-PLT-04-04
    In plain words: Platform administrator offboards a tenant after a confirmation.
    @dependencies none
    Class RTM: US-PLT01-005 | ST-PLT01-005-BE-02 | C-PLT01-05 | A04 AC-SEC-PLT-04-04
    """

    def validate_reason(self):
        """
        @method OffboardRequestSchema.validate_reason
        @story US-PLT01-005
        """
        # TODO: Offboarding needs a reason and the typed tenant code, checked on the server
        raise NotImplementedError

    def validate_confirm_code(self):
        """
        @method OffboardRequestSchema.validate_confirm_code
        @story US-PLT01-005
        """
        # TODO: Offboarding needs a reason and the typed tenant code, checked on the server
        raise NotImplementedError

