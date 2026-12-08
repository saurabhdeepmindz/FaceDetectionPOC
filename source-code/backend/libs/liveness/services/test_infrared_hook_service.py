"""
@file     libs/liveness/services/test_infrared_hook_service.py
@module   Device API: live person
@description
  Tests of the infrared check.
  In plain words: flat or empty infrared images fail; a failed check overrides a pass; a refusal is never turned into a pass.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/test_infrared_hook_service.py
@lld-synced v0.1
@status   built
@story    US-API03-005
@subtask  ST-API03-005-BE-04
"""

import pytest

from libs.liveness import InfraredHookService, LivenessVerdict
from libs.ml_runtime import DecodedImage, InfraredStats

IMG = DecodedImage(10, 10, b"x")
PASS = LivenessVerdict(True, "burst", 0.9, "LIVE_MULTI_FRAME_VERIFIED", signals={"rule": 0.0})


class Stats:
    def __init__(self, contrast=30.0, brightness=120.0, face=True) -> None:
        self.s, self.calls = InfraredStats(contrast, brightness, face), 0

    def infrared_stats(self, image):
        self.calls += 1
        return self.s


class TestInfraredHook:
    """
    @class TestInfraredHook
    @story US-API03-005
    @subtask ST-API03-005-BE-04
    In plain words: the tests of the infrared check.
    """

    @pytest.mark.parametrize(("stats", "code"), [
        (Stats(contrast=13.9), "IR_FLAT_SURFACE_SPOOF"), (Stats(brightness=19.9), "IR_FLAT_SURFACE_SPOOF"),
        (Stats(brightness=245.1), "IR_FLAT_SURFACE_SPOOF"), (Stats(face=False), "IR_NO_LIVE_FACE"),
        (Stats(contrast=14.0, brightness=20.0), None), (Stats(brightness=245.0), None)])
    def test_flat_surface_refused(self, stats, code):
        """
        @tc TC-API03-005-J01
        @story US-API03-005
        """
        assert InfraredHookService(stats).check(IMG) == code

    def test_no_face_is_named_before_flatness(self):
        """
        @tc TC-API03-005-P01
        @story US-API03-005
        """
        assert InfraredHookService(Stats(contrast=1.0, face=False)).check(IMG) == "IR_NO_LIVE_FACE"

    def test_fail_overrides_pass(self):
        """
        @tc TC-API03-005-J02
        @story US-API03-005
        """
        v = InfraredHookService(Stats(contrast=2.0)).combine(PASS, IMG)
        assert (v.is_live, v.tier, v.code, v.score, v.signals) == (False, "infrared", "IR_FLAT_SURFACE_SPOOF", 0.9, {"rule": 0.0})

    def test_a_good_infrared_image_keeps_the_pass(self):
        """
        @tc TC-API03-005-P02
        @story US-API03-005
        """
        assert InfraredHookService(Stats()).combine(PASS, IMG) is PASS

    def test_a_refusal_is_never_turned_into_a_pass_and_costs_no_measurement(self):
        """
        @tc TC-API03-005-J03
        @story US-API03-005
        """
        stats, no = Stats(), LivenessVerdict(False, "burst", 0.1, "STATIC_REPLAY_DETECTED")
        assert InfraredHookService(stats).combine(no, IMG) is no and stats.calls == 0

    def test_switch_off_ignored_and_said(self):
        """
        @tc TC-API03-005-P03
        @story US-API03-005
        """
        from libs.liveness import (
            BurstLivenessService,
            LivenessCheckService,
            LivenessInput,
            SinglePhotoLivenessService,
        )
        from libs.ml_runtime import BurstSignals, ModelScore

        class M:
            def score(self, image):
                return ModelScore(0.9, True)

        class S:
            def burst_signals(self, images):
                return BurstSignals(0.7, 0.3, 0.4, 0.01, 0.01)

        stats = Stats(contrast=1.0)
        svc = LivenessCheckService(BurstLivenessService(M(), S()), SinglePhotoLivenessService(M()), InfraredHookService(stats))
        off = svc.check(LivenessInput([IMG, IMG], ir_image=IMG, infrared_on=False))
        on = svc.check(LivenessInput([IMG, IMG], ir_image=IMG, infrared_on=True))
        assert (off.is_live, off.infrared_ignored) == (True, True) and (on.is_live, on.code) == (False, "IR_FLAT_SURFACE_SPOOF") and stats.calls == 1
