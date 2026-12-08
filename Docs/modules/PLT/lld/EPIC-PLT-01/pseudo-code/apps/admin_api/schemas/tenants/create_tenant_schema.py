"""
@file     apps/admin_api/schemas/tenants/create_tenant_schema.py
@module   Input handling
@description
  Platform administrator creates a tenant with limits and a first administrator.
  In plain words: Platform administrator creates a tenant with limits and a first administrator. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/apps/admin_api/schemas/tenants/create_tenant_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-02
@contract C-PLT01-02
"""

class CreateTenantSchema:
    """
    @class CreateTenantSchema
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-02
    @contract C-PLT01-02
    @owasp A03 AC-SEC-PLT-05-02
    @owasp A03 AC-SEC-PLT-05-08
    In plain words: Platform administrator creates a tenant with limits and a first administrator.
    @dependencies none
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-02 | C-PLT01-02 | A03 AC-SEC-PLT-05-02; A03 AC-SEC-PLT-05-08
    """

    def validate_short_code(self):
        """
        @method CreateTenantSchema.validate_short_code
        @story US-PLT01-002
        """
        # TODO: Every field of create tenant is checked for type, length, format and range; all wrong fields are named; nothing is saved
        raise NotImplementedError

    def validate_region_rule(self):
        """
        @method CreateTenantSchema.validate_region_rule
        @story US-PLT01-002
        """
        # TODO: Every field of create tenant is checked for type, length, format and range; all wrong fields are named; nothing is saved
        raise NotImplementedError

    def validate_limits(self):
        """
        @method CreateTenantSchema.validate_limits
        @story US-PLT01-002
        """
        # TODO: Every field of create tenant is checked for type, length, format and range; all wrong fields are named; nothing is saved
        raise NotImplementedError

    def validate_admin_email(self):
        """
        @method CreateTenantSchema.validate_admin_email
        @story US-PLT01-002
        """
        # TODO: Every field of create tenant is checked for type, length, format and range; all wrong fields are named; nothing is saved
        raise NotImplementedError

    def validate_text(self):
        """
        @method CreateTenantSchema.validate_text
        @story US-PLT01-002
        """
        # TODO: Every field of create tenant is checked for type, length, format and range; all wrong fields are named; nothing is saved
        raise NotImplementedError

