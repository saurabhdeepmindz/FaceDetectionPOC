"""
@file     apps/admin_api/schemas/employees/replace_photo_request_schema.py
@module   Input handling
@description
  forbid unknown fields.
  In plain words: forbid unknown fields. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/apps/admin_api/schemas/employees/replace_photo_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-002
@subtask  ST-TEN03-002-BE-02
@contract C-TEN03-02
"""

class ReplacePhotoRequest:
    """
    @class ReplacePhotoRequest
    @story US-TEN03-002
    @subtask ST-TEN03-002-BE-02
    @contract C-TEN03-02
    In plain words: forbid unknown fields.
    @dependencies none
    Class RTM: US-TEN03-002 | ST-TEN03-002-BE-02 | C-TEN03-02
    """

    def validate_photo_base64(self):
        """
        @method ReplacePhotoRequest.validate_photo_base64
        @story US-TEN03-002
        """
        # TODO: steps of ReplacePhotoRequest.validate_photo_base64 as the LLD slice describes them
        raise NotImplementedError

