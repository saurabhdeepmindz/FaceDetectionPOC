"""
@file     libs/employees/ports/group_directory_port.py
@module   Platform security
@description
  Tenant Admin or Viewer lists, searches and filters employees (server).
  In plain words: Tenant Admin or Viewer lists, searches and filters employees (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-02
@lld-file docs/modules/TEN/lld/EPIC-TEN-02/LLD-EPIC-TEN-02-employee-list-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-02/pseudo-code/libs/employees/ports/group_directory_port.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN02-001
@subtask  ST-TEN02-001-BE-03
@contract C-TEN02-01
"""

class GroupDirectoryPort:
    """
    @class GroupDirectoryPort
    @story US-TEN02-001
    @subtask ST-TEN02-001-BE-03
    @contract C-TEN02-01
    In plain words: part of Tenant Admin or Viewer lists, searches and filters employees (server).
    @dependencies none
    Class RTM: US-TEN02-001 | ST-TEN02-001-BE-03 | C-TEN02-01
    """

    def find_group_ids_by_name(self):
        """
        @method GroupDirectoryPort.find_group_ids_by_name
        @story US-TEN02-001
        """
        # TODO: steps of GroupDirectoryPort.find_group_ids_by_name as the LLD slice describes them
        raise NotImplementedError

    def names_for(self):
        """
        @method GroupDirectoryPort.names_for
        @story US-TEN02-001
        """
        # TODO: steps of GroupDirectoryPort.names_for as the LLD slice describes them
        raise NotImplementedError

    def get_group(self):
        """
        @method GroupDirectoryPort.get_group
        @story US-TEN02-001
        """
        # TODO: steps of GroupDirectoryPort.get_group as the LLD slice describes them
        raise NotImplementedError

class GroupInfo:
    """
    @class GroupInfo
    @story US-TEN02-001
    @subtask ST-TEN02-001-BE-03
    @contract C-TEN02-01
    In plain words: part of Tenant Admin or Viewer lists, searches and filters employees (server).
    @dependencies none
    Class RTM: US-TEN02-001 | ST-TEN02-001-BE-03 | C-TEN02-01
    """

    def run(self):
        """
        @method GroupInfo.run
        @story US-TEN02-001
        """
        # TODO: steps of GroupInfo.run as the LLD slice describes them
        raise NotImplementedError

