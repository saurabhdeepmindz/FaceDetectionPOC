"""
@file     libs/sites/enums/group_state_enum.py
@module   Platform security
@description
  Tenant Admin or Viewer reads the sites and groups of the tenant (server).
  In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/libs/sites/enums/group_state_enum.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-001
@subtask  ST-TEN04-001-BE-03
@contract C-TEN04-05
"""

class GroupState:
    """
    @class GroupState
    @story US-TEN04-001
    @subtask ST-TEN04-001-BE-03
    @contract C-TEN04-05
    In plain words: Tenant Admin or Viewer reads the sites and groups of the tenant (server).
    @dependencies none
    Class RTM: US-TEN04-001 | ST-TEN04-001-BE-03 | C-TEN04-05
    """

    def active(self):
        """
        @method GroupState.active
        @story US-TEN04-001
        """
        # TODO: steps of GroupState.active as the LLD slice describes them
        raise NotImplementedError

    def deactivated(self):
        """
        @method GroupState.deactivated
        @story US-TEN04-001
        """
        # TODO: steps of GroupState.deactivated as the LLD slice describes them
        raise NotImplementedError

    def unknown(self):
        """
        @method GroupState.unknown
        @story US-TEN04-001
        """
        # TODO: steps of GroupState.unknown as the LLD slice describes them
        raise NotImplementedError

