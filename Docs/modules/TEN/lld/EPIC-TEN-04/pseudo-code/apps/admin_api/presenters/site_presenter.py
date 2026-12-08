"""
@file     apps/admin_api/presenters/site_presenter.py
@module   Access control
@description
  Tenant Admin or Viewer reads the sites and groups of the tenant (server).
  In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/apps/admin_api/presenters/site_presenter.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-001
@subtask  ST-TEN04-001-BE-11
@contract C-TEN04-01
"""

class SitePresenter:
    """
    @class SitePresenter
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-11
    @contract C-TEN04-01
    In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server).
    @dependencies none
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-11 | C-TEN04-01
    """

    def present_list(self):
        """
        @method SitePresenter.present_list
        @story US-TEN04-001
        """
        # TODO: steps of SitePresenter.present_list as the LLD slice describes them
        raise NotImplementedError

    def present_item(self):
        """
        @method SitePresenter.present_item
        @story US-TEN04-001
        """
        # TODO: steps of SitePresenter.present_item as the LLD slice describes them
        raise NotImplementedError

