"""
@file     libs/tenants/services/onboarding_service.py
@module   Input handling
@description
  Platform administrator creates a tenant with limits and a first administrator.
  In plain words: Platform administrator creates a tenant with limits and a first administrator. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/services/onboarding_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-002
@subtask  ST-PLT01-002-BE-03
@contract C-PLT01-02
"""

class OnboardingService:
    """
    @class OnboardingService
    @story US-PLT01-002
    @subtask ST-PLT01-002-BE-03
    @contract C-PLT01-02
    @owasp A04 AC-SEC-PLT-05-05
    @owasp A09 AC-SEC-PLT-05-10
    In plain words: Platform administrator creates a tenant with limits and a first administrator.
    @dependencies none
    Class RTM: US-PLT01-002 | ST-PLT01-002-BE-03 | C-PLT01-02 | A04 AC-SEC-PLT-05-05; A09 AC-SEC-PLT-05-10
    """

    def create_tenant(self):
        """
        @method OnboardingService.create_tenant
        @story US-PLT01-002
        """
        # TODO: step 1: Guard: Super Administrator only; any other caller is refused and logged (control step for AC-SEC-PLT-05-01). (uses platform_role_dependency.require_super_admin)
        # TODO: step 2: Look up the Idempotency-Key; a seen key returns the first result (control step for AC-SEC-PLT-05-04). (uses IdempotencyGuard.run_once)
        # TODO: step 3: Validate every field and return all wrong fields together; region required for cloud-hosted and absent for on-premise; strip line breaks from the e-mail (control steps for AC-SEC-PLT-05-02, 05-03). (uses CreateTenantSchema.validate_short_code, CreateTenantSchema.validate_region_rule, CreateTenantSchema.validate_limits, CreateTenantSchema.validate_admin_email, CreateTenantSchema.validate_text)
        # TODO: step 4: Check the short code case-insensitively against every tenant, Offboarded ones included; the unique index closes the race of two calls at once (control step for AC-SEC-PLT-05-04). (uses TenantRepository.get_by_short_code_ci, ShortCodeInUseException)
        # TODO: step 5: In one unit of work: insert the tenant (Active) and its limits, create the first administrator without a password, store the key; any failure undoes all (control step for AC-SEC-PLT-05-05). (uses UnitOfWork.run, TenantRepository.insert, TenantLimitsRepository.create, FirstAdminPort.create_first_admin)
        # TODO: step 6: After the commit ask for the invitation; a mail failure does not undo the tenant, `invitation_sent` is false. (uses InvitationService.send_first_admin_invitation)
        # TODO: step 7: Write the audit entry: who, when, tenant, delivery type, starting limits, invitation result (control step for AC-SEC-PLT-05-10). Answer 201 with the presenter shape. (uses OnboardingService.write_creation_audit, AuditService.record_event, TenantPresenter.present_created)
        raise NotImplementedError

    def write_creation_audit(self):
        """
        @method OnboardingService.write_creation_audit
        @story US-PLT01-002
        """
        # TODO: Tenant, limits and first administrator are saved in one unit of work; a failed step leaves nothing behind
        raise NotImplementedError

