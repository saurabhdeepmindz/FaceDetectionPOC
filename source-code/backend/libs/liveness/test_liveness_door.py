"""
@file     libs/liveness/test_liveness_door.py
@module   Device API: live person
@description
  Tests of the liveness door, pass codes and ports.
  In plain words: the three pass codes exist; the ports work with a stub.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/test_liveness_door.py
@lld-synced v0.1
@status   built
@story    US-API03-001
@subtask  ST-API03-001-BE-01
"""

import libs.liveness as door
from libs.liveness import LivenessInput, LivenessVerdict, LivePassCode, LivePersonCheckPort
from libs.ml_runtime import BurstSignals, BurstSignalsPort, DecodedImage, LivePersonModelPort, ModelScore


class TestLivenessDoor:
    """
    @class TestLivenessDoor
    @story US-API03-001
    @subtask ST-API03-001-BE-01
    In plain words: the tests of the liveness door and ports.
    """

    def test_door_and_pass_codes(self):
        """
        @tc TC-API03-003-J03
        @story US-API03-003
        """
        assert all(hasattr(door, n) for n in door.__all__)
        assert {c.value for c in LivePassCode} == {"LIVE_MULTI_FRAME_VERIFIED", "LIVE_CHALLENGE_FLOW_VERIFIED", "LIVE_PASSIVE_VERIFIED", "LIVE_3D_HEAD_TURN_VERIFIED"}  # R106 added the head-turn pass code

    def test_check_port_contract(self):
        """
        @tc TC-API03-001-J02
        @story US-API03-001
        """
        class Stub:
            def check(self, data: LivenessInput) -> LivenessVerdict:
                return LivenessVerdict(True, "burst", 0.9, LivePassCode.LIVE_MULTI_FRAME_VERIFIED.value)

        checker: LivePersonCheckPort = Stub()
        v = checker.check(LivenessInput([DecodedImage(1, 1, b"")]))
        assert v.is_live and v.tier == "burst" and v.signals == {} and v.weaker_tier is False

    def test_model_and_signal_ports_contract(self):
        """
        @tc TC-API03-002-J01
        @story US-API03-002
        """
        class Model:
            def score(self, image: DecodedImage) -> ModelScore:
                return ModelScore(0.9, True)

        class Signals:
            def burst_signals(self, images: list[DecodedImage]) -> BurstSignals:
                return BurstSignals(0.6, 0.2, 0.3, 0.01, 0.0)

        m: LivePersonModelPort = Model()
        s: BurstSignalsPort = Signals()
        img = DecodedImage(1, 1, b"")
        assert m.score(img).labelled_real is True and s.burst_signals([img, img]).face_change == 0.6
