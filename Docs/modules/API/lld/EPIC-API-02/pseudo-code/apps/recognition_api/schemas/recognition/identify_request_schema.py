"""
@file     apps/recognition_api/schemas/recognition/identify_request_schema.py
@module   Configuration and delivery
@description
  Integrator developer gets clean validation of every field and image.
  In plain words: Integrator developer gets clean validation of every field and image. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/schemas/recognition/identify_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-010
@subtask  ST-API02-010-BE-02
@contract C-API02-02
"""

class IdentifyRequest:
    """
    @class IdentifyRequest
    @story US-API02-010
    @subtask ST-API02-010-BE-02
    @contract C-API02-02
    @owasp A04 AC-SEC-API-02-17
    In plain words: Integrator developer gets clean validation of every field and image.
    @dependencies none
    Class RTM: US-API02-010 | ST-API02-010-BE-02 | C-API02-02 | A04 AC-SEC-API-02-17
    """

    def check_fields(self):
        """
        @method IdentifyRequest.check_fields
        @story US-API02-010
        """
        # TODO: No request field can switch a check off or loosen it; unknown fields are refused
        raise NotImplementedError

    def to_command(self):
        """
        @method IdentifyRequest.to_command
        @story US-API02-010
        """
        # TODO: No request field can switch a check off or loosen it; unknown fields are refused
        raise NotImplementedError

