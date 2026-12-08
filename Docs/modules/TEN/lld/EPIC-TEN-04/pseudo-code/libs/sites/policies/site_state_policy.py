"""
@file     libs/sites/policies/site_state_policy.py
@module   Audit and logging
@description
  Tenant Admin deactivates or activates a group (server).
  In plain words: Tenant Admin deactivates or activates a group (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/libs/sites/policies/site_state_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-004
@subtask  ST-TEN04-004-BE-03
@contract C-TEN04-04
"""

class SiteStatePolicy:
    """
    @class SiteStatePolicy
    @story US-TEN04-004
    @subtask ST-TEN04-004-BE-03
    @contract C-TEN04-04
    @owasp A04 AC-SEC-TEN-11-06
    In plain words: Tenant Admin deactivates or activates a group (server).
    @dependencies none
    Class RTM: US-TEN04-004 | ST-TEN04-004-BE-03 | C-TEN04-04 | A04 AC-SEC-TEN-11-06
    """

    def allowed(self):
        """
        @method SiteStatePolicy.allowed
        @story US-TEN04-004
        """
        # TODO: A change that is not an allowed transition (deactivate a deactivated entry) is refused and the state stays
        raise NotImplementedError

