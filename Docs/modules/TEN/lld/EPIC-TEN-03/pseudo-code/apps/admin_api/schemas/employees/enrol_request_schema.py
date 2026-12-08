"""
@file     apps/admin_api/schemas/employees/enrol_request_schema.py
@module   Access control
@description
  forbid unknown fields.
  In plain words: forbid unknown fields. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-03
@lld-file docs/modules/TEN/lld/EPIC-TEN-03/LLD-EPIC-TEN-03-employee-photo-upload-v0.1.md
@pseudo-source docs/modules/TEN/lld/EPIC-TEN-03/pseudo-code/apps/admin_api/schemas/employees/enrol_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-TEN03-001
@subtask  ST-TEN03-001-BE-14
@contract C-TEN03-01
"""

class EnrolEmployeeRequest:
    """
    @class EnrolEmployeeRequest
    @story US-TEN03-001
    @subtask ST-TEN03-001-BE-14
    @contract C-TEN03-01
    In plain words: forbid unknown fields.
    @dependencies none
    Class RTM: US-TEN03-001 | ST-TEN03-001-BE-14 | C-TEN03-01
    """

    def validate_text(self):
        """
        @method EnrolEmployeeRequest.validate_text
        @story US-TEN03-001
        """
        # TODO: steps of EnrolEmployeeRequest.validate_text as the LLD slice describes them
        raise NotImplementedError

    def validate_photo_base64(self):
        """
        @method EnrolEmployeeRequest.validate_photo_base64
        @story US-TEN03-001
        """
        # TODO: steps of EnrolEmployeeRequest.validate_photo_base64 as the LLD slice describes them
        raise NotImplementedError

