"""
@file     libs/sites/services/group_directory_service.py
@module   Access control
@description
  Tenant Admin or Viewer reads the sites and groups of the tenant (server).
  In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/libs/sites/services/group_directory_service.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-001
@subtask  ST-TEN04-001-BE-17
@contract C-TEN04-01
"""

class GroupDirectoryService:
    """
    @class GroupDirectoryService
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-17
    @contract C-TEN04-01
    In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server).
    @dependencies none
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-17 | C-TEN04-01
    """

    def find_group_ids_by_name(self):
        """
        @method GroupDirectoryService.find_group_ids_by_name
        @story US-TEN04-001
        """
        # TODO: steps of GroupDirectoryService.find_group_ids_by_name as the LLD slice describes them
        raise NotImplementedError

    def names_for(self):
        """
        @method GroupDirectoryService.names_for
        @story US-TEN04-001
        """
        # TODO: steps of GroupDirectoryService.names_for as the LLD slice describes them
        raise NotImplementedError

    def get_group(self):
        """
        @method GroupDirectoryService.get_group
        @story US-TEN04-001
        """
        # TODO: steps of GroupDirectoryService.get_group as the LLD slice describes them
        raise NotImplementedError

