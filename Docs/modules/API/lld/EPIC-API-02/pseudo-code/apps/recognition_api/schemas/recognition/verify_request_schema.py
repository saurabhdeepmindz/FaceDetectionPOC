"""
@file     apps/recognition_api/schemas/recognition/verify_request_schema.py
@module   Configuration and delivery
@description
  Integrator developer gets clean validation of every field and image.
  In plain words: Integrator developer gets clean validation of every field and image. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/schemas/recognition/verify_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-010
@subtask  ST-API02-010-BE-01
@contract C-API02-01
"""

class VerifyRequest:
    """
    @class VerifyRequest
    @story US-API02-010
    @subtask ST-API02-010-BE-01
    @contract C-API02-01
    @owasp A03 AC-SEC-API-02-04
    In plain words: Integrator developer gets clean validation of every field and image.
    @dependencies none
    Class RTM: US-API02-010 | ST-API02-010-BE-01 | C-API02-01 | A03 AC-SEC-API-02-04
    """

    def check_fields(self):
        """
        @method VerifyRequest.check_fields
        @story US-API02-010
        """
        # TODO: Every field has type, length, format and range (top_k 1 to 10, threshold range); hostile text stays plain text; unknown fields are refused
        raise NotImplementedError

    def to_command(self):
        """
        @method VerifyRequest.to_command
        @story US-API02-010
        """
        # TODO: Every field has type, length, format and range (top_k 1 to 10, threshold range); hostile text stays plain text; unknown fields are refused
        raise NotImplementedError

