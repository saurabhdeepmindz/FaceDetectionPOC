"""
@file     libs/liveness/services/single_photo_liveness_service.py
@module   Session and credentials
@description
  Integrator developer can still use a single photo when the terminal cannot send a burst.
  In plain words: Integrator developer can still use a single photo when the terminal cannot send a burst. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/single_photo_liveness_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-004
@subtask  ST-API03-004-BE-01
@contract C-API03-01
"""

class SinglePhotoLivenessService:
    """
    @class SinglePhotoLivenessService
    @story US-API03-004
    @subtask ST-API03-004-BE-01
    @contract C-API03-01
    In plain words: Integrator developer can still use a single photo when the terminal cannot send a burst.
    @dependencies none
    Class RTM: US-API03-004 | ST-API03-004-BE-01 | C-API03-01
    """

    def check(self):
        """
        @method SinglePhotoLivenessService.check
        @story US-API03-004
        """
        # TODO: step 1: Decode is done by the capture stage; take the one image. (uses LivenessInput)
        # TODO: step 2: Score it with both models. (uses LivePersonModelPort.score)
        # TODO: step 3: Compare the real score with 0.58 (a setting). At or above: LIVE_PASSIVE_VERIFIED. Below: SPOOF_DETECTED_PASSIVE_PAD. (uses LivenessSettings)
        # TODO: step 4: Return tier 1 and the reason; the presenter marks tier 1 as the weaker check. (uses LivenessVerdict)
        raise NotImplementedError

