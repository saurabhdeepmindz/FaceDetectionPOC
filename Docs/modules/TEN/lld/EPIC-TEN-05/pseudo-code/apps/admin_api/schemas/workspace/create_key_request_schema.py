"""
@file     apps/admin_api/schemas/workspace/create_key_request_schema.py
@module   Input handling
@description
  Create an API key and return the secret once (server).
  In plain words: Create an API key and return the secret once (server). Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/apps/admin_api/schemas/workspace/create_key_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-002
@subtask  ST-TEN05-002-BE-09
@contract C-TEN05-02
"""

class CreateKeyRequestSchema:
    """
    @class CreateKeyRequestSchema
    @story US-TEN05-002
    @subtask ST-TEN05-002-BE-09
    @contract C-TEN05-02
    @owasp A03 AC-SEC-TEN-12-10
    In plain words: Create an API key and return the secret once (server).
    @dependencies none
    Class RTM: US-TEN05-002 | ST-TEN05-002-BE-09 | C-TEN05-02 | A03 AC-SEC-TEN-12-10
    """

    def validate_fields(self):
        """
        @method CreateKeyRequestSchema.validate_fields
        @story US-TEN05-002
        """
        # TODO: Request fields checked by type, length and range at the door; unknown fields refused
        raise NotImplementedError

