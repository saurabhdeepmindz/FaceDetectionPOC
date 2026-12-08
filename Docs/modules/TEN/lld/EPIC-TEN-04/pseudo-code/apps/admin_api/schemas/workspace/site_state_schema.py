"""
@file     apps/admin_api/schemas/workspace/site_state_schema.py
@module   Audit and logging
@description
  forbid unknown fields.
  In plain words: forbid unknown fields. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/apps/admin_api/schemas/workspace/site_state_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-004
@subtask  ST-TEN04-004-BE-01
@contract C-TEN04-04
"""

class SiteStateRequest:
    """
    @class SiteStateRequest
    @story US-TEN04-004
    @subtask ST-TEN04-004-BE-01
    @contract C-TEN04-04
    In plain words: forbid unknown fields.
    @dependencies none
    Class RTM: US-TEN04-004 | ST-TEN04-004-BE-01 | C-TEN04-04
    """

    def state(self):
        """
        @method SiteStateRequest.state
        @story US-TEN04-004
        """
        # TODO: steps of SiteStateRequest.state as the LLD slice describes them
        raise NotImplementedError

