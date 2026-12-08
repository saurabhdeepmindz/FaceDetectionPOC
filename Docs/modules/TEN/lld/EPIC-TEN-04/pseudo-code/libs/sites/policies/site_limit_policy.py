"""
@file     libs/sites/policies/site_limit_policy.py
@module   Input handling
@description
  Tenant Admin adds a site or group (server).
  In plain words: Tenant Admin adds a site or group (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/libs/sites/policies/site_limit_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-002
@subtask  ST-TEN04-002-BE-07
@contract C-TEN04-02
"""

class SiteLimitPolicy:
    """
    @class SiteLimitPolicy
    @story US-TEN04-002
    @subtask ST-TEN04-002-BE-07
    @contract C-TEN04-02
    @owasp A04 AC-SEC-TEN-11-11
    In plain words: Tenant Admin adds a site or group (server).
    @dependencies none
    Class RTM: US-TEN04-002 | ST-TEN04-002-BE-07 | C-TEN04-02 | A04 AC-SEC-TEN-11-11
    """

    def check(self):
        """
        @method SiteLimitPolicy.check
        @story US-TEN04-002
        """
        # TODO: A tenant at the maximum number of entries cannot add another
        raise NotImplementedError

