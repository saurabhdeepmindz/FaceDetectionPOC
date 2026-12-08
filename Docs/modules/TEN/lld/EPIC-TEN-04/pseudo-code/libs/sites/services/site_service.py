"""
@file     libs/sites/services/site_service.py
@module   Access control
@description
  Tenant Admin or Viewer reads the sites and groups of the tenant (server).
  In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/libs/sites/services/site_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-001
@subtask  ST-TEN04-001-BE-12
@contract C-TEN04-01
"""

class SiteService:
    """
    @class SiteService
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-12
    @contract C-TEN04-01
    @owasp A09 AC-SEC-TEN-11-08
    @owasp A09 AC-SEC-TEN-11-08
    In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server).
    @dependencies none
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-12 | C-TEN04-01 | A09 AC-SEC-TEN-11-08; A09 AC-SEC-TEN-11-08
    """

    def list_sites(self):
        """
        @method SiteService.list_sites
        @story US-TEN04-001
        """
        # TODO: step 1: Guard: valid session, role sites.read (Tenant Admin or Viewer); a platform user is refused with a security-log entry (uses SessionAuthenticationService.authenticate; RolePermissionPolicy.is_allowed)
        # TODO: step 2: Turn the tenant from the session into a scope object (uses TenantScopeService.scope_for)
        # TODO: step 3: Validate `state` (active, deactivated, all; default all) (uses SiteListQuery.validate_state)
        # TODO: step 4: Read the tenant's entries ordered by name (bound parameters, tenant filter) (uses DatabaseSiteRepository.list_with_counts)
        # TODO: step 5: Read employee counts per group in one grouped read and join them in memory (uses EmployeeCountPort.count_by_group)
        # TODO: step 6: Shape the rows (site_id, name, employee_count, state) with no-store headers (uses SitePresenter.present_list; NoStoreMiddleware.dispatch)
        raise NotImplementedError

class SiteService:
    """
    @class SiteService
    @story US-TEN04-002
    @subtask ST-TEN04-002-BE-05
    @contract C-TEN04-02
    @owasp A09 AC-SEC-TEN-11-08
    @owasp A09 AC-SEC-TEN-11-08
    In plain words: Tenant Admin adds a site or group (server).
    @dependencies none
    Class RTM: US-TEN04-002 | ST-TEN04-002-BE-05 | C-TEN04-02 | A09 AC-SEC-TEN-11-08; A09 AC-SEC-TEN-11-08
    """

    def add_site(self):
        """
        @method SiteService.add_site
        @story US-TEN04-002
        """
        # TODO: step 1: Guard: role sites.write (Tenant Admin only), tenant writable, Idempotency-Key; a repeat with the same key returns the first reply (uses RolePermissionPolicy.is_allowed; IdempotencyService.run_once)
        # TODO: step 2: Validate the name: 3 to 60 characters, letters, digits, space and . , - _ ( ) & / only, not blank; quotes, markup and statement separators are refused naming `name` (uses SiteCreateRequest.validate_name; SiteNamePolicy.validate)
        # TODO: step 3: Make the name key (lower case, spaces removed) and refuse when it exists in the tenant (uses SiteNamePolicy.normalise; DatabaseSiteRepository.name_key_exists)
        # TODO: step 4: Refuse when the tenant is at the maximum (100) (uses SiteLimitPolicy.check; DatabaseSiteRepository.count)
        # TODO: step 5: One unit of work: insert the entry as active, write the audit entry (who, what, when); commit; the unique index turns a race into DUPLICATE_NAME (uses UnitOfWork.begin; DatabaseSiteRepository.insert; AuditService.record)
        # TODO: step 6: Reply 201 with the entry (employee_count 0) (uses SitePresenter.present_item)
        # TODO: step 7: On a refusal write an audit entry (refused) in its own transaction (uses AuditService.record (SiteAuditAction.refused))
        raise NotImplementedError

class SiteService:
    """
    @class SiteService
    @story US-TEN04-003
    @subtask ST-TEN04-003-BE-04
    @contract C-TEN04-03
    @owasp A09 AC-SEC-TEN-11-08
    @owasp A09 AC-SEC-TEN-11-08
    In plain words: Tenant Admin renames a site or group (server).
    @dependencies none
    Class RTM: US-TEN04-003 | ST-TEN04-003-BE-04 | C-TEN04-03 | A09 AC-SEC-TEN-11-08; A09 AC-SEC-TEN-11-08
    """

    def rename_site(self):
        """
        @method SiteService.rename_site
        @story US-TEN04-003
        """
        # TODO: Add writes who, what and when to the audit log (also when refused)
        raise NotImplementedError

