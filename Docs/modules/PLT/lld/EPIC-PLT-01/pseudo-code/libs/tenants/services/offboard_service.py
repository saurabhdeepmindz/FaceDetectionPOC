"""
@file     libs/tenants/services/offboard_service.py
@module   Audit and logging
@description
  Platform administrator offboards a tenant after a confirmation.
  In plain words: Platform administrator offboards a tenant after a confirmation. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-01
@lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/libs/tenants/services/offboard_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT01-005
@subtask  ST-PLT01-005-BE-03
@contract C-PLT01-05
"""

class OffboardService:
    """
    @class OffboardService
    @story US-PLT01-005
    @subtask ST-PLT01-005-BE-03
    @contract C-PLT01-05
    @owasp A04 AC-SEC-PLT-04-05
    In plain words: Platform administrator offboards a tenant after a confirmation.
    @dependencies none
    Class RTM: US-PLT01-005 | ST-PLT01-005-BE-03 | C-PLT01-05 | A04 AC-SEC-PLT-04-05
    """

    def offboard(self):
        """
        @method OffboardService.offboard
        @story US-PLT01-005
        """
        # TODO: step 1: Role, identifier format, Idempotency-Key (as in apply_step). (uses platform_role_dependency.require_super_admin, IdempotencyGuard.run_once)
        # TODO: step 2: Reason present and confirm_code equal to the tenant's code, checked on the server whatever the screen did (control step for AC-SEC-PLT-04-04). (uses OffboardRequestSchema.validate_reason, OffboardRequestSchema.validate_confirm_code)
        # TODO: step 3: The step must be allowed (Active or Suspended to Offboarded). (uses TenantStatusPolicy.is_allowed)
        # TODO: step 4: In one unit of work: delete templates, delete keys, set status Offboarded with `offboarded_at`, set `usage_retain_until` (12 months, Suggested), write the audit entry; any failure undoes every earlier deletion (control step for AC-SEC-PLT-04-05). (uses UnitOfWork.run, TenantDataRemovalPort.delete_all_for_tenant, OffboardService.keep_usage_record, LifecycleService.write_status_audit)
        # TODO: step 5: After the commit clear the key cache; templates and keys no longer exist for any role (control step for AC-SEC-PLT-04-07). (uses KeyCacheAdapter.clear_tenant)
        raise NotImplementedError

    def keep_usage_record(self):
        """
        @method OffboardService.keep_usage_record
        @story US-PLT01-005
        """
        # TODO: A failed deletion undoes every earlier deletion of the action and leaves the status unchanged
        raise NotImplementedError

