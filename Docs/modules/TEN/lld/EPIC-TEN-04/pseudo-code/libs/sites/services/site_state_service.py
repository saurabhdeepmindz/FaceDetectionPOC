"""
@file     libs/sites/services/site_state_service.py
@module   Audit and logging
@description
  Tenant Admin deactivates or activates a group (server).
  In plain words: Tenant Admin deactivates or activates a group (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/libs/sites/services/site_state_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-004
@subtask  ST-TEN04-004-BE-02
@contract C-TEN04-04
"""

class SiteStateService:
    """
    @class SiteStateService
    @story US-TEN04-004
    @subtask ST-TEN04-004-BE-02
    @contract C-TEN04-04
    @owasp A09 AC-SEC-TEN-11-08
    In plain words: Tenant Admin deactivates or activates a group (server).
    @dependencies none
    Class RTM: US-TEN04-004 | ST-TEN04-004-BE-02 | C-TEN04-04 | A09 AC-SEC-TEN-11-08
    """

    def set_state(self):
        """
        @method SiteStateService.set_state
        @story US-TEN04-004
        """
        # TODO: step 1: Guard as in 6.3 step 1; validate site_id and the wanted state (active or deactivated) (uses RolePermissionPolicy.is_allowed; SiteStateRequest)
        # TODO: step 2: Read the entry inside the tenant scope (uses DatabaseSiteRepository.get)
        # TODO: step 3: Check the transition: only active to deactivated and back; anything else is refused and the state stays (uses SiteStatePolicy.allowed; InvalidSiteTransitionException)
        # TODO: step 4: One unit of work: set the status, write the audit entry (deactivated or activated); commit (uses UnitOfWork.begin; DatabaseSiteRepository.set_state; AuditService.record)
        # TODO: step 5: After the commit clear the cached state of this group so checks stop or resume at once (uses GroupStateCachePort.invalidate)
        # TODO: step 6: Reply the entry with its employee count (unchanged) (uses SitePresenter.present_item)
        raise NotImplementedError

