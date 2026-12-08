"""
@file     apps/admin_api/schemas/workspace/site_rename_schema.py
@module   Session and credentials
@description
  forbid unknown fields.
  In plain words: forbid unknown fields. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@lld-file docs/modules/TEN/lld/EPIC-TEN-04/LLD-EPIC-TEN-04-sites-and-groups-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-04/pseudo-code/apps/admin_api/schemas/workspace/site_rename_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN04-003
@subtask  ST-TEN04-003-BE-02
@contract C-TEN04-03
"""

class SiteRenameRequest:
    """
    @class SiteRenameRequest
    @story US-TEN04-003
    @subtask ST-TEN04-003-BE-02
    @contract C-TEN04-03
    In plain words: forbid unknown fields.
    @dependencies none
    Class RTM: US-TEN04-003 | ST-TEN04-003-BE-02 | C-TEN04-03
    """

    def validate_name(self):
        """
        @method SiteRenameRequest.validate_name
        @story US-TEN04-003
        """
        # TODO: steps of SiteRenameRequest.validate_name as the LLD slice describes them
        raise NotImplementedError

