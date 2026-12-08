"""
@file     libs/sites/repositories/site/contract.py
@module   Access control
@description
  Tenant Admin or Viewer reads the sites and groups of the tenant (server).
  In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/libs/sites/repositories/site/contract.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-001
@subtask  ST-TEN04-001-BE-13
@contract C-TEN04-01
"""

class SiteRepository:
    """
    @class SiteRepository
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-13
    @contract C-TEN04-01
    In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server).
    @dependencies none
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-13 | C-TEN04-01
    """

    def list_with_counts(self):
        """
        @method SiteRepository.list_with_counts
        @story US-TEN04-001
        """
        # TODO: steps of SiteRepository.list_with_counts as the LLD slice describes them
        raise NotImplementedError

    def get(self):
        """
        @method SiteRepository.get
        @story US-TEN04-001
        """
        # TODO: steps of SiteRepository.get as the LLD slice describes them
        raise NotImplementedError

    def insert(self):
        """
        @method SiteRepository.insert
        @story US-TEN04-001
        """
        # TODO: steps of SiteRepository.insert as the LLD slice describes them
        raise NotImplementedError

    def rename(self):
        """
        @method SiteRepository.rename
        @story US-TEN04-001
        """
        # TODO: steps of SiteRepository.rename as the LLD slice describes them
        raise NotImplementedError

    def set_state(self):
        """
        @method SiteRepository.set_state
        @story US-TEN04-001
        """
        # TODO: steps of SiteRepository.set_state as the LLD slice describes them
        raise NotImplementedError

    def count(self):
        """
        @method SiteRepository.count
        @story US-TEN04-001
        """
        # TODO: steps of SiteRepository.count as the LLD slice describes them
        raise NotImplementedError

    def name_key_exists(self):
        """
        @method SiteRepository.name_key_exists
        @story US-TEN04-001
        """
        # TODO: steps of SiteRepository.name_key_exists as the LLD slice describes them
        raise NotImplementedError

