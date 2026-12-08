"""
@file     libs/sites/enums/site_audit_action_enum.py
@module   Platform security
@description
  Tenant Admin adds a site or group (server).
  In plain words: Tenant Admin adds a site or group (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/libs/sites/enums/site_audit_action_enum.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-002
@subtask  ST-TEN04-002-BE-02
@contract C-TEN04-02
"""

class SiteAuditAction:
    """
    @class SiteAuditAction
    @story US-TEN04-002
    @subtask ST-TEN04-002-BE-02
    @contract C-TEN04-02
    In plain words: Tenant Admin adds a site or group (server).
    @dependencies none
    Class RTM: US-TEN04-002 | ST-TEN04-002-BE-02 | C-TEN04-02
    """

    def created(self):
        """
        @method SiteAuditAction.created
        @story US-TEN04-002
        """
        # TODO: steps of SiteAuditAction.created as the LLD slice describes them
        raise NotImplementedError

    def renamed(self):
        """
        @method SiteAuditAction.renamed
        @story US-TEN04-002
        """
        # TODO: steps of SiteAuditAction.renamed as the LLD slice describes them
        raise NotImplementedError

    def deactivated(self):
        """
        @method SiteAuditAction.deactivated
        @story US-TEN04-002
        """
        # TODO: steps of SiteAuditAction.deactivated as the LLD slice describes them
        raise NotImplementedError

    def activated(self):
        """
        @method SiteAuditAction.activated
        @story US-TEN04-002
        """
        # TODO: steps of SiteAuditAction.activated as the LLD slice describes them
        raise NotImplementedError

    def refused(self):
        """
        @method SiteAuditAction.refused
        @story US-TEN04-002
        """
        # TODO: steps of SiteAuditAction.refused as the LLD slice describes them
        raise NotImplementedError

