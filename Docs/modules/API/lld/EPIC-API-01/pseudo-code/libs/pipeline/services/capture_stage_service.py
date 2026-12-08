"""
@file     libs/pipeline/services/capture_stage_service.py
@module   Input handling
@description
  Integrator developer gets a clear reason when a photo is not good enough.
  In plain words: Integrator developer gets a clear reason when a photo is not good enough. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/services/capture_stage_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API01-002
@subtask  ST-API01-002-BE-11
@contract C-API01-01
"""

class CaptureStageService:
    """
    @class CaptureStageService
    @story US-API01-002
    @subtask ST-API01-002-BE-11
    @contract C-API01-01
    In plain words: Integrator developer gets a clear reason when a photo is not good enough.
    @dependencies none
    Class RTM: US-API01-002 | ST-API01-002-BE-11 | C-API01-01
    """

    def run(self):
        """
        @method CaptureStageService.run
        @story US-API01-002
        """
        # TODO: step 1: If a challenge_id was sent, consume it once; unknown, expired, used or another tenant's challenge is INVALID_OR_REPLAYED_CHALLENGE and nothing else runs. (uses LivePersonPort.consume_challenge)
        # TODO: step 2: Decode every photo in memory. An unreadable or wrong-type image is INVALID_IMAGE. The images are never written. (uses ImageDecoderPort.decode)
        # TODO: step 3: Choose the tier from the input: frames (burst), image (single photo), ir_image added. (uses CaptureStageService._pick_tier)
        # TODO: step 4: Run the gate with the enrolment profile: face height at least 20 percent and 80 pixels, sharpness 45, brightness 38 to 225, second face under 20 percent of the main face, centre and head pose. Return the first failing code with message and hint. (uses GateProfilePolicy.enrol_profile; PresenceGatePort.assess)
        # TODO: step 5: Pick the best photo by the gate figures (the gate returns its index). (uses GateVerdict.best)
        # TODO: step 6: Run the live-person check for the tier. A failed infrared check overrides a pass. A spoof returns its code and stops. (uses LivePersonPort.check)
        # TODO: step 7: Return the best photo, the gate figures and the live verdict. Nothing is stored here. (uses CaptureResult)
        raise NotImplementedError

    def _pick_tier(self):
        """
        @method CaptureStageService._pick_tier
        @story US-API01-002
        """
        # TODO: steps of CaptureStageService._pick_tier as the LLD slice describes them
        raise NotImplementedError

    def _gate(self):
        """
        @method CaptureStageService._gate
        @story US-API01-002
        """
        # TODO: steps of CaptureStageService._gate as the LLD slice describes them
        raise NotImplementedError

    def _live(self):
        """
        @method CaptureStageService._live
        @story US-API01-002
        """
        # TODO: steps of CaptureStageService._live as the LLD slice describes them
        raise NotImplementedError

