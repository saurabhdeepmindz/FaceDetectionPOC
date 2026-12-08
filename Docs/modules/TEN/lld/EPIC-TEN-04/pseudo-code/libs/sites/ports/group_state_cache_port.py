"""
@file     libs/sites/ports/group_state_cache_port.py
@module   Audit and logging
@description
  Tenant Admin deactivates or activates a group (server).
  In plain words: Tenant Admin deactivates or activates a group (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/libs/sites/ports/group_state_cache_port.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-004
@subtask  ST-TEN04-004-BE-05
@contract C-TEN04-04
"""

class GroupStateCachePort:
    """
    @class GroupStateCachePort
    @story US-TEN04-004
    @subtask ST-TEN04-004-BE-05
    @contract C-TEN04-04
    In plain words: Tenant Admin deactivates or activates a group (server).
    @dependencies none
    Class RTM: US-TEN04-004 | ST-TEN04-004-BE-05 | C-TEN04-04
    """

    def get(self):
        """
        @method GroupStateCachePort.get
        @story US-TEN04-004
        """
        # TODO: steps of GroupStateCachePort.get as the LLD slice describes them
        raise NotImplementedError

    def put(self):
        """
        @method GroupStateCachePort.put
        @story US-TEN04-004
        """
        # TODO: steps of GroupStateCachePort.put as the LLD slice describes them
        raise NotImplementedError

    def invalidate(self):
        """
        @method GroupStateCachePort.invalidate
        @story US-TEN04-004
        """
        # TODO: steps of GroupStateCachePort.invalidate as the LLD slice describes them
        raise NotImplementedError

