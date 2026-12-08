"""
@file     apps/recognition_api/schemas/liveness/liveness_response_schema.py
@module   Access control
@description
  Integrator developer asks only whether a real person is in front of the camera.
  In plain words: Integrator developer asks only whether a real person is in front of the camera. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/schemas/liveness/liveness_response_schema.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-001
@subtask  ST-API03-001-BE-04
@contract C-API03-01
"""

class LivenessResponse:
    """
    @class LivenessResponse
    @story US-API03-001
    @subtask ST-API03-001-BE-04
    @contract C-API03-01
    In plain words: part of Integrator developer asks only whether a real person is in front of the camera.
    @dependencies none
    Class RTM: US-API03-001 | ST-API03-001-BE-04 | C-API03-01
    """

    def from_verdict(self):
        """
        @method LivenessResponse.from_verdict
        @story US-API03-001
        """
        # TODO: steps of LivenessResponse.from_verdict as the LLD slice describes them
        raise NotImplementedError

class LivenessData:
    """
    @class LivenessData
    @story US-API03-001
    @subtask ST-API03-001-BE-04
    @contract C-API03-01
    In plain words: part of Integrator developer asks only whether a real person is in front of the camera.
    @dependencies none
    Class RTM: US-API03-001 | ST-API03-001-BE-04 | C-API03-01
    """

    def run(self):
        """
        @method LivenessData.run
        @story US-API03-001
        """
        # TODO: steps of LivenessData.run as the LLD slice describes them
        raise NotImplementedError

