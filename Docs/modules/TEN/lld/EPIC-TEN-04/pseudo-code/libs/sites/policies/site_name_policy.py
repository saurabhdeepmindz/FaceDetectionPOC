"""
@file     libs/sites/policies/site_name_policy.py
@module   Input handling
@description
  Tenant Admin adds a site or group (server).
  In plain words: Tenant Admin adds a site or group (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/libs/sites/policies/site_name_policy.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-002
@subtask  ST-TEN04-002-BE-06
@contract C-TEN04-02
"""

class SiteNamePolicy:
    """
    @class SiteNamePolicy
    @story US-TEN04-002
    @subtask ST-TEN04-002-BE-06
    @contract C-TEN04-02
    @owasp A03 AC-SEC-TEN-11-05
    In plain words: Tenant Admin adds a site or group (server).
    @dependencies none
    Class RTM: US-TEN04-002 | ST-TEN04-002-BE-06 | C-TEN04-02 | A03 AC-SEC-TEN-11-05
    """

    def normalise(self):
        """
        @method SiteNamePolicy.normalise
        @story US-TEN04-002
        """
        # TODO: A name that is too long, too short, blank, with markup, quotes or statement separators is refused naming the field; the rest is plain text
        raise NotImplementedError

    def validate(self):
        """
        @method SiteNamePolicy.validate
        @story US-TEN04-002
        """
        # TODO: A name that is too long, too short, blank, with markup, quotes or statement separators is refused naming the field; the rest is plain text
        raise NotImplementedError

