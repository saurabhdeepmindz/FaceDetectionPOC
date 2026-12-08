"""
@file     apps/recognition_api/schemas/liveness/liveness_request_schema.py
@module   Error handling
@description
  Integrator developer gets clean validation of every field and image.
  In plain words: Integrator developer gets clean validation of every field and image. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/schemas/liveness/liveness_request_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-010
@subtask  ST-API03-010-BE-01
@contract C-API03-01
"""

class LivenessRequest:
    """
    @class LivenessRequest
    @story US-API03-010
    @subtask ST-API03-010-BE-01
    @contract C-API03-01
    @owasp A03 AC-SEC-API-03-04
    In plain words: Integrator developer gets clean validation of every field and image.
    @dependencies none
    Class RTM: US-API03-010 | ST-API03-010-BE-01 | C-API03-01 | A03 AC-SEC-API-03-04
    """

    def check_fields(self):
        """
        @method LivenessRequest.check_fields
        @story US-API03-010
        """
        # TODO: Every field has type, length, format and range; frames 2 to 5; hostile text stays plain text; unknown fields are refused
        raise NotImplementedError

    def to_command(self):
        """
        @method LivenessRequest.to_command
        @story US-API03-010
        """
        # TODO: Every field has type, length, format and range; frames 2 to 5; hostile text stays plain text; unknown fields are refused
        raise NotImplementedError

