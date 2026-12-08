"""
@file     apps/recognition_api/schemas/liveness/challenge_response_schema.py
@module   Audit and logging
@description
  Integrator developer asks for a single-use challenge before a capture.
  In plain words: Integrator developer asks for a single-use challenge before a capture. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/schemas/liveness/challenge_response_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-006
@subtask  ST-API03-006-BE-03
@contract C-API03-02
"""

class ChallengeResponse:
    """
    @class ChallengeResponse
    @story US-API03-006
    @subtask ST-API03-006-BE-03
    @contract C-API03-02
    In plain words: Integrator developer asks for a single-use challenge before a capture.
    @dependencies none
    Class RTM: US-API03-006 | ST-API03-006-BE-03 | C-API03-02
    """

    def from_challenge(self):
        """
        @method ChallengeResponse.from_challenge
        @story US-API03-006
        """
        # TODO: steps of ChallengeResponse.from_challenge as the LLD slice describes them
        raise NotImplementedError

