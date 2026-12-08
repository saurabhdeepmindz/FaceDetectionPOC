"""
@file     libs/liveness/services/burst_liveness_service.py
@module   Input handling
@description
  Integrator developer sends a burst of photos and gets the burst check by default.
  In plain words: Integrator developer sends a burst of photos and gets the burst check by default. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/burst_liveness_service.py
@lld-synced v0.1
@status   pseudo
@story    US-API03-002
@subtask  ST-API03-002-BE-05
@contract C-API03-01
"""

class BurstLivenessService:
    """
    @class BurstLivenessService
    @story US-API03-002
    @subtask ST-API03-002-BE-05
    @contract C-API03-01
    In plain words: Integrator developer sends a burst of photos and gets the burst check by default.
    @dependencies none
    Class RTM: US-API03-002 | ST-API03-002-BE-05 | C-API03-01
    """

    def check(self):
        """
        @method BurstLivenessService.check
        @story US-API03-002
        """
        # TODO: step 1: Check the frame count against 2 to 5; otherwise 400 naming frames (the schema stops it first; this is the second lock). (uses LivenessSettings)
        # TODO: step 2: Score each photo with both models through the port; take the mean, the lowest and the share labelled real (majority). (uses LivePersonModelPort.score; BurstLivenessService._majority)
        # TODO: step 3: Ask the signal port for the largest pixel change inside the face, the rigidity and speed of the face flow against its surround, the landmark movement and the glare. (uses BurstSignalsPort.burst_signals)
        # TODO: step 4: Pass scores and signals to the decision rules. (uses BurstDecisionPolicy.decide)
        # TODO: step 5: Return tier 2, score and reason; keep the signals for the log only. Pass code is LIVE_CHALLENGE_FLOW_VERIFIED when a valid challenge was used, otherwise LIVE_MULTI_FRAME_VERIFIED. (uses LivenessVerdict)
        raise NotImplementedError

    def _score_frames(self):
        """
        @method BurstLivenessService._score_frames
        @story US-API03-002
        """
        # TODO: steps of BurstLivenessService._score_frames as the LLD slice describes them
        raise NotImplementedError

    def _majority(self):
        """
        @method BurstLivenessService._majority
        @story US-API03-002
        """
        # TODO: steps of BurstLivenessService._majority as the LLD slice describes them
        raise NotImplementedError

