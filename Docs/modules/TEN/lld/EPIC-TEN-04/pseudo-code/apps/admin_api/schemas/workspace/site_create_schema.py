"""
@file     apps/admin_api/schemas/workspace/site_create_schema.py
@module   Input handling
@description
  forbid unknown fields.
  In plain words: forbid unknown fields. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/apps/admin_api/schemas/workspace/site_create_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-002
@subtask  ST-TEN04-002-BE-04
@contract C-TEN04-02
"""

class SiteCreateRequest:
    """
    @class SiteCreateRequest
    @story US-TEN04-002
    @subtask ST-TEN04-002-BE-04
    @contract C-TEN04-02
    In plain words: forbid unknown fields.
    @dependencies none
    Class RTM: US-TEN04-002 | ST-TEN04-002-BE-04 | C-TEN04-02
    """

    def validate_name(self):
        """
        @method SiteCreateRequest.validate_name
        @story US-TEN04-002
        """
        # TODO: steps of SiteCreateRequest.validate_name as the LLD slice describes them
        raise NotImplementedError

