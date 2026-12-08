"""
@file     apps/recognition_api/schemas/recognition/identify_response_schema.py
@module   Input handling
@description
  Integrator developer identifies a person in one group.
  In plain words: Integrator developer identifies a person in one group. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/schemas/recognition/identify_response_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-API02-003
@subtask  ST-API02-003-BE-02
@contract C-API02-02
"""

class IdentifyResponse:
    """
    @class IdentifyResponse
    @story US-API02-003
    @subtask ST-API02-003-BE-02
    @contract C-API02-02
    In plain words: part of Integrator developer identifies a person in one group.
    @dependencies none
    Class RTM: US-API02-003 | ST-API02-003-BE-02 | C-API02-02
    """

    def from_result(self):
        """
        @method IdentifyResponse.from_result
        @story US-API02-003
        """
        # TODO: steps of IdentifyResponse.from_result as the LLD slice describes them
        raise NotImplementedError

class Candidate:
    """
    @class Candidate
    @story US-API02-003
    @subtask ST-API02-003-BE-02
    @contract C-API02-02
    In plain words: part of Integrator developer identifies a person in one group.
    @dependencies none
    Class RTM: US-API02-003 | ST-API02-003-BE-02 | C-API02-02
    """

    def run(self):
        """
        @method Candidate.run
        @story US-API02-003
        """
        # TODO: steps of Candidate.run as the LLD slice describes them
        raise NotImplementedError

