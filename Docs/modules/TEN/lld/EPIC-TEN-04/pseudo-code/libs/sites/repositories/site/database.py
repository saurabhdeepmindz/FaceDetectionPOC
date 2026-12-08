"""
@file     libs/sites/repositories/site/database.py
@module   Access control
@description
  Tenant Admin or Viewer reads the sites and groups of the tenant (server).
  In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/libs/sites/repositories/site/database.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-001
@subtask  ST-TEN04-001-BE-14
@contract C-TEN04-01
"""

class DatabaseSiteRepository:
    """
    @class DatabaseSiteRepository
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-14
    @contract C-TEN04-01
    @owasp A01 AC-SEC-TEN-11-02
    In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server).
    @dependencies none
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-14 | C-TEN04-01 | A01 AC-SEC-TEN-11-02
    """

    def list_with_counts(self):
        """
        @method DatabaseSiteRepository.list_with_counts
        @story US-TEN04-001
        """
        # TODO: The id of a site of tenant B in a rename or state call changes and returns nothing; same answer as 'not found'
        raise NotImplementedError

    def get(self):
        """
        @method DatabaseSiteRepository.get
        @story US-TEN04-001
        """
        # TODO: The id of a site of tenant B in a rename or state call changes and returns nothing; same answer as 'not found'
        raise NotImplementedError

class DatabaseSiteRepository:
    """
    @class DatabaseSiteRepository
    @story US-TEN04-002
    @subtask ST-TEN04-002-BE-09
    @contract C-TEN04-02
    @owasp A01 AC-SEC-TEN-11-02
    In plain words: Tenant Admin adds a site or group (server).
    @dependencies none
    Class RTM: US-TEN04-002 | ST-TEN04-002-BE-09 | C-TEN04-02 | A01 AC-SEC-TEN-11-02
    """

    def insert(self):
        """
        @method DatabaseSiteRepository.insert
        @story US-TEN04-002
        """
        # TODO: The id of a site of tenant B in a rename or state call changes and returns nothing; same answer as 'not found'
        raise NotImplementedError

    def count(self):
        """
        @method DatabaseSiteRepository.count
        @story US-TEN04-002
        """
        # TODO: The id of a site of tenant B in a rename or state call changes and returns nothing; same answer as 'not found'
        raise NotImplementedError

    def name_key_exists(self):
        """
        @method DatabaseSiteRepository.name_key_exists
        @story US-TEN04-002
        """
        # TODO: The id of a site of tenant B in a rename or state call changes and returns nothing; same answer as 'not found'
        raise NotImplementedError

class DatabaseSiteRepository:
    """
    @class DatabaseSiteRepository
    @story US-TEN04-003
    @subtask ST-TEN04-003-BE-05
    @contract C-TEN04-03
    @owasp A01 AC-SEC-TEN-11-02
    In plain words: Tenant Admin renames a site or group (server).
    @dependencies none
    Class RTM: US-TEN04-003 | ST-TEN04-003-BE-05 | C-TEN04-03 | A01 AC-SEC-TEN-11-02
    """

    def rename(self):
        """
        @method DatabaseSiteRepository.rename
        @story US-TEN04-003
        """
        # TODO: The id of a site of tenant B in a rename or state call changes and returns nothing; same answer as 'not found'
        raise NotImplementedError

class DatabaseSiteRepository:
    """
    @class DatabaseSiteRepository
    @story US-TEN04-004
    @subtask ST-TEN04-004-BE-07
    @contract C-TEN04-04
    @owasp A01 AC-SEC-TEN-11-02
    In plain words: Tenant Admin deactivates or activates a group (server).
    @dependencies none
    Class RTM: US-TEN04-004 | ST-TEN04-004-BE-07 | C-TEN04-04 | A01 AC-SEC-TEN-11-02
    """

    def set_state(self):
        """
        @method DatabaseSiteRepository.set_state
        @story US-TEN04-004
        """
        # TODO: The id of a site of tenant B in a rename or state call changes and returns nothing; same answer as 'not found'
        raise NotImplementedError

