"""
@file     libs/tenants/services/allowance_warning_service.py
@module   Audit and logging
@description
  Tenant administrator is warned when 80% of the monthly allowance is used.
  In plain words: Tenant administrator is warned when 80% of the monthly allowance is used. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@lld-file docs/modules/PLT/lld/EPIC-PLT-02/LLD-EPIC-PLT-02-limits-and-features-v0.1.md
@pseudo-source docs/modules/PLT/lld/EPIC-PLT-02/pseudo-code/libs/tenants/services/allowance_warning_service.py
@lld-synced v0.1
@status   pseudo
@story    US-PLT02-008
@subtask  ST-PLT02-008-BE-02
"""

class AllowanceWarningService:
    """
    @class AllowanceWarningService
    @story US-PLT02-008
    @subtask ST-PLT02-008-BE-02
    @owasp A01 AC-SEC-PLT-06-10
    In plain words: Tenant administrator is warned when 80% of the monthly allowance is used.
    @dependencies none
    Class RTM: US-PLT02-008 | ST-PLT02-008-BE-02 | no contract | A01 AC-SEC-PLT-06-10
    """

    def evaluate_all(self):
        """
        @method AllowanceWarningService.evaluate_all
        @story US-PLT02-008
        """
        # TODO: step 1: Once a day read each active tenant's limits and its used count of this month. (uses TenantLimitsRepository.get, UsageCounterService.month_total)
        # TODO: step 2: Apply the 80% rule; a tenant without an allowance is skipped. (uses AllowanceWarningPolicy.should_warn)
        # TODO: step 3: Insert the month's flag once; if it already exists nothing more happens (one warning per month). (uses AllowanceWarningRepository.insert_once)
        # TODO: step 4: Notify only the administrators of this tenant, with this tenant's figures only (control step for AC-SEC-PLT-06-10). (uses AllowanceWarningService.notify_tenant_admins, TenantAdminContactPort.admin_contacts, WarningNotifierPort.notify)
        # TODO: step 5: Write the audit entry; when the month changes the new month has no flag, so a new warning can come. (uses AuditService.record_event)
        raise NotImplementedError

    def warn_tenant(self):
        """
        @method AllowanceWarningService.warn_tenant
        @story US-PLT02-008
        """
        # TODO: A warning goes only to that tenant's administrators and shows only that tenant's figures
        raise NotImplementedError

    def notify_tenant_admins(self):
        """
        @method AllowanceWarningService.notify_tenant_admins
        @story US-PLT02-008
        """
        # TODO: A warning goes only to that tenant's administrators and shows only that tenant's figures
        raise NotImplementedError

