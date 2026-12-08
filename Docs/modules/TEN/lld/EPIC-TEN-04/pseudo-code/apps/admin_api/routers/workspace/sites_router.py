"""
@file     apps/admin_api/routers/workspace/sites_router.py
@module   Access control
@description
  Tenant Admin or Viewer reads the sites and groups of the tenant (server).
  In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/apps/admin_api/routers/workspace/sites_router.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-001
@subtask  ST-TEN04-001-BE-08
@contract C-TEN04-01
"""

class sites_router:
    """
    @class sites_router
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-08
    @contract C-TEN04-01
    @owasp A01 AC-SEC-TEN-11-04
    In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server).
    @dependencies none
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-08 | C-TEN04-01 | A01 AC-SEC-TEN-11-04
    """

    def list_sites(self):
        """
        @method sites_router.list_sites
        @story US-TEN04-001
        """
        # TODO: step 1: Guard: valid session, role sites.read (Tenant Admin or Viewer); a platform user is refused with a security-log entry (uses SessionAuthenticationService.authenticate; RolePermissionPolicy.is_allowed)
        # TODO: step 2: Turn the tenant from the session into a scope object (uses TenantScopeService.scope_for)
        # TODO: step 3: Validate `state` (active, deactivated, all; default all) (uses SiteListQuery.validate_state)
        # TODO: step 4: Read the tenant's entries ordered by name (bound parameters, tenant filter) (uses DatabaseSiteRepository.list_with_counts)
        # TODO: step 5: Read employee counts per group in one grouped read and join them in memory (uses EmployeeCountPort.count_by_group)
        # TODO: step 6: Shape the rows (site_id, name, employee_count, state) with no-store headers (uses SitePresenter.present_list; NoStoreMiddleware.dispatch)
        raise NotImplementedError

class sites_router:
    """
    @class sites_router
    @story US-TEN04-002
    @subtask ST-TEN04-002-BE-03
    @contract C-TEN04-02
    @owasp A01 AC-SEC-TEN-11-04
    In plain words: Tenant Admin adds a site or group (server).
    @dependencies none
    Class RTM: US-TEN04-002 | ST-TEN04-002-BE-03 | C-TEN04-02 | A01 AC-SEC-TEN-11-04
    """

    def add_site(self):
        """
        @method sites_router.add_site
        @story US-TEN04-002
        """
        # TODO: A call with no valid sign-in lists or changes nothing
        raise NotImplementedError

class sites_router:
    """
    @class sites_router
    @story US-TEN04-003
    @subtask ST-TEN04-003-BE-01
    @contract C-TEN04-03
    @owasp A01 AC-SEC-TEN-11-04
    In plain words: Tenant Admin renames a site or group (server).
    @dependencies none
    Class RTM: US-TEN04-003 | ST-TEN04-003-BE-01 | C-TEN04-03 | A01 AC-SEC-TEN-11-04
    """

    def patch_site(self):
        """
        @method sites_router.patch_site
        @story US-TEN04-003
        """
        # TODO: A call with no valid sign-in lists or changes nothing
        raise NotImplementedError

