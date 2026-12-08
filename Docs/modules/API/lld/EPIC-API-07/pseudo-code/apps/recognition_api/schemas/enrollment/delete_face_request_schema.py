"""
@file     apps/recognition_api/schemas/enrollment/delete_face_request_schema.py
@module   Access control
@description
  Delete an employee's face data from a device call.
  In plain words: Delete an employee's face data from a device call. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-07
@lld-file docs/modules/API/lld/EPIC-API-07/LLD-EPIC-API-07-privacy-and-data-protection-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-07/pseudo-code/apps/recognition_api/schemas/enrollment/delete_face_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-API07-001
@subtask  ST-API07-001-BE-02
@contract C-API07-01
"""

class DeleteFaceRequestSchema:
    """
    @class DeleteFaceRequestSchema
    @story US-API07-001
    @subtask ST-API07-001-BE-02
    @contract C-API07-01
    @owasp A03 AC-SEC-API-07-05
    In plain words: Delete an employee's face data from a device call.
    @dependencies none
    Class RTM: US-API07-001 | ST-API07-001-BE-02 | C-API07-01 | A03 AC-SEC-API-07-05
    """

    def check_external_user_id(self):
        """
        @method DeleteFaceRequestSchema.check_external_user_id
        @story US-API07-001
        """
        # TODO: Ids checked for length and characters; hostile text treated as text; field named in the refusal
        raise NotImplementedError

    def check_group_id(self):
        """
        @method DeleteFaceRequestSchema.check_group_id
        @story US-API07-001
        """
        # TODO: Ids checked for length and characters; hostile text treated as text; field named in the refusal
        raise NotImplementedError

