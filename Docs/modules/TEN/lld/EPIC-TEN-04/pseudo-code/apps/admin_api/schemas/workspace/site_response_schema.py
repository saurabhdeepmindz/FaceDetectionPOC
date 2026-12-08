"""
@file     apps/admin_api/schemas/workspace/site_response_schema.py
@module   Access control
@description
  Tenant Admin or Viewer reads the sites and groups of the tenant (server).
  In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/apps/admin_api/schemas/workspace/site_response_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-001
@subtask  ST-TEN04-001-BE-10
@contract C-TEN04-01
"""

class SiteItem:
    """
    @class SiteItem
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-10
    @contract C-TEN04-01
    In plain words: part of Tenant Admin or Viewer reads the sites and groups of the tenant (server).
    @dependencies none
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-10 | C-TEN04-01
    """

    def site_id(self):
        """
        @method SiteItem.site_id
        @story US-TEN04-001
        """
        # TODO: steps of SiteItem.site_id as the LLD slice describes them
        raise NotImplementedError

    def name(self):
        """
        @method SiteItem.name
        @story US-TEN04-001
        """
        # TODO: steps of SiteItem.name as the LLD slice describes them
        raise NotImplementedError

    def employee_count(self):
        """
        @method SiteItem.employee_count
        @story US-TEN04-001
        """
        # TODO: steps of SiteItem.employee_count as the LLD slice describes them
        raise NotImplementedError

    def state(self):
        """
        @method SiteItem.state
        @story US-TEN04-001
        """
        # TODO: steps of SiteItem.state as the LLD slice describes them
        raise NotImplementedError

    def items(self):
        """
        @method SiteItem.items
        @story US-TEN04-001
        """
        # TODO: steps of SiteItem.items as the LLD slice describes them
        raise NotImplementedError

class SiteListResponse:
    """
    @class SiteListResponse
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-10
    @contract C-TEN04-01
    In plain words: part of Tenant Admin or Viewer reads the sites and groups of the tenant (server).
    @dependencies none
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-10 | C-TEN04-01
    """

    def run(self):
        """
        @method SiteListResponse.run
        @story US-TEN04-001
        """
        # TODO: steps of SiteListResponse.run as the LLD slice describes them
        raise NotImplementedError

