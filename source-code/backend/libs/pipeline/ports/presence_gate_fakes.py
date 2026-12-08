"""
@file     libs/pipeline/ports/presence_gate_fakes.py
@module   Platform security
@description
  Stand-in presence gate for development and test.
  In plain words: one good centred face for any set of photos; the figures say `stand_in`.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/ports/presence_gate_fakes.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-07
"""

from libs.ml_runtime import DecodedImage
from libs.pipeline.ports.presence_gate_port import GateProfile, GateVerdict


class FakePresenceGate:
    """
    @class FakePresenceGate
    @story US-API01-002
    @subtask ST-API01-002-BE-07
    In plain words: `assess(images, profile)` passes with the first photo as the best and the figures of one good centred face plus `stand_in: True`. It is bound only when
    the setting PIPELINE_STAND_INS is on (development and test; production refuses to start with it on). Fewer than one photo is refused as NO_FACE.
    @dependencies PresenceGatePort
    Class RTM: US-API01-002 | ST-API01-002-BE-07 | no contract
    """

    FIGURES = {"face_height_pct": 40.0, "face_center_offset_pct": 2.0, "yaw": 0.0, "pitch": 0.0, "roll": 0.0, "faces_found": 1, "background_faces_ignored": 0,
               "stand_in": True}

    def assess(self, images: list[DecodedImage], profile: GateProfile) -> GateVerdict:
        """
        @method FakePresenceGate.assess
        @story US-API01-002
        """
        if not images:
            return GateVerdict(False, "NO_FACE", "No face was found.", "Stand in front of the camera.")
        return GateVerdict(True, best_index=0, figures=dict(self.FIGURES))
