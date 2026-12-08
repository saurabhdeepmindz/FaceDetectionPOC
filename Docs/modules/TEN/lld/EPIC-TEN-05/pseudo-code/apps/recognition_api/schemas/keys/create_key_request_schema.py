"""
@file     apps/recognition_api/schemas/keys/create_key_request_schema.py
@module   Configuration and delivery
@description
  List and create keys with an administrator-scope key.
  In plain words: List and create keys with an administrator-scope key. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@lld-file docs/modules/TEN/lld/EPIC-TEN-05/LLD-EPIC-TEN-05-api-keys-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-05/pseudo-code/apps/recognition_api/schemas/keys/create_key_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN05-005
@subtask  ST-TEN05-005-BE-02
@contract C-TEN05-05
"""

class CreateKeyRequestSchema:
    """
    @class CreateKeyRequestSchema
    @story US-TEN05-005
    @subtask ST-TEN05-005-BE-02
    @contract C-TEN05-05
    @owasp A03 AC-SEC-TEN-12-10
    In plain words: List and create keys with an administrator-scope key.
    @dependencies none
    Class RTM: US-TEN05-005 | ST-TEN05-005-BE-02 | C-TEN05-05 | A03 AC-SEC-TEN-12-10
    """

    def validate_fields(self):
        """
        @method CreateKeyRequestSchema.validate_fields
        @story US-TEN05-005
        """
        # TODO: Request fields checked by type, length and range at the door; unknown fields refused
        raise NotImplementedError

