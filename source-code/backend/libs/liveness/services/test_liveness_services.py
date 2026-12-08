"""
@file     libs/liveness/services/test_liveness_services.py
@module   Device API: live person
@description
  Tests of the burst, single-photo and tier services, and the spoof refusal.
  In plain words: the verdicts, the pass codes, the weaker-tier mark and the infrared switch.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/test_liveness_services.py
@lld-synced v0.1
@status   built
@story    US-API03-002
@subtask  ST-API03-002-BE-10
"""

import pytest

from libs.common import InvalidRequestException, ServiceUnavailableException
from libs.liveness import (
    BurstLivenessService,
    LivenessCheckService,
    LivenessInput,
    LivenessVerdict,
    SinglePhotoLivenessService,
    SpoofRejectedException,
)
from libs.ml_runtime import BurstSignals, DecodedImage, ModelScore

IMG = DecodedImage(10, 10, b"x")
GOOD = BurstSignals(0.7, 0.3, 0.4, 0.01, 0.01)


class Model:
    def __init__(self, *scores: float) -> None:
        self.scores, self.i = list(scores), 0

    def score(self, image):
        v = self.scores[self.i % len(self.scores)]
        self.i += 1
        return ModelScore(v, v >= 0.5)


class Signals:
    def __init__(self, signals=GOOD) -> None:
        self.signals = signals

    def burst_signals(self, images):
        return self.signals


def burst(model=None, signals=None):
    return BurstLivenessService(model or Model(0.9), Signals(signals or GOOD))


class TestBurstService:
    """
    @class TestBurstService
    @story US-API03-002
    @subtask ST-API03-002-BE-10
    In plain words: the tests of the burst service.
    """

    def test_live_with_pass_code_by_challenge(self):
        """
        @tc TC-API03-002-J01
        @story US-API03-002
        """
        plain = burst().check(LivenessInput([IMG, IMG, IMG]))
        flow = burst().check(LivenessInput([IMG, IMG], challenge_used=True))
        assert (plain.is_live, plain.tier, plain.code, plain.weaker_tier) == (True, "burst", "LIVE_MULTI_FRAME_VERIFIED", False)
        assert flow.code == "LIVE_CHALLENGE_FLOW_VERIFIED" and plain.signals["face_change"] == 0.7

    def test_spoof_verdict_carries_the_rule_code_and_signals(self):
        """
        @tc TC-API03-002-P01
        @story US-API03-002
        """
        v = burst(Model(0.3), None).check(LivenessInput([IMG, IMG]))
        assert (v.is_live, v.code) == (False, "SPOOF_DETECTED_MULTI_FRAME_PAD") and v.signals["rule"] == 2.0
        frozen = burst(signals=BurstSignals(0.1, 0.3, 0.4, 0.01, 0.01)).check(LivenessInput([IMG, IMG]))
        assert frozen.code == "STATIC_REPLAY_DETECTED"

    def test_frame_count_is_2_to_5(self):
        """
        @tc TC-API03-002-J04
        @story US-API03-002
        """
        for count in (0, 1, 6):
            with pytest.raises(InvalidRequestException) as seen:
                burst().check(LivenessInput([IMG] * count))
            assert seen.value.issues[0]["field"] == "frames"

    def test_majority_and_mean_use_every_photo(self):
        """
        @tc TC-API03-002-P04
        @story US-API03-002
        """
        v = burst(Model(0.9, 0.3, 0.3)).check(LivenessInput([IMG, IMG, IMG]))  # only a third are real
        assert v.is_live is False and abs(v.signals["real_share"] - 1 / 3) < 1e-9


class TestSingleService:
    """
    @class TestSingleService
    @story US-API03-004
    @subtask ST-API03-004-BE-01
    In plain words: the tests of the single-photo service.
    """

    def test_pass_and_fail_at_the_setting(self):
        """
        @tc TC-API03-004-J01
        @story US-API03-004
        """
        ok = SinglePhotoLivenessService(Model(0.58)).check(LivenessInput([IMG]))
        bad = SinglePhotoLivenessService(Model(0.579)).check(LivenessInput([IMG]))
        assert (ok.is_live, ok.code, ok.tier, ok.weaker_tier) == (True, "LIVE_PASSIVE_VERIFIED", "single", True)
        assert (bad.is_live, bad.code, bad.weaker_tier) == (False, "SPOOF_DETECTED_PASSIVE_PAD", True)

    def test_exactly_one_image(self):
        """
        @tc TC-API03-004-P01
        @story US-API03-004
        """
        for count in (0, 2):
            with pytest.raises(InvalidRequestException):
                SinglePhotoLivenessService(Model(0.9)).check(LivenessInput([IMG] * count))


class Hook:
    def __init__(self, fail: bool) -> None:
        self.fail, self.seen = fail, []

    def combine(self, verdict, ir_image):
        self.seen.append(ir_image)
        return LivenessVerdict(False, "infrared", 0.0, "IR_FLAT_SURFACE_SPOOF") if self.fail else verdict


def checker(hook=None):
    return LivenessCheckService(burst(), SinglePhotoLivenessService(Model(0.9)), hook)


class TestTierAndInfrared:
    """
    @class TestTierAndInfrared
    @story US-API03-005
    @subtask ST-API03-005-BE-04
    In plain words: the tests of the tier choice and the infrared switch.
    """

    def test_tier_from_the_number_of_photos(self):
        """
        @tc TC-API03-005-J03
        @story US-API03-005
        """
        assert checker().check(LivenessInput([IMG, IMG])).tier == "burst" and checker().check(LivenessInput([IMG])).tier == "single"

    def test_switch_off_ignores_the_infrared_image_and_says_so(self):
        """
        @tc TC-API03-005-P03
        @story US-API03-005
        """
        hook = Hook(fail=True)
        v = checker(hook).check(LivenessInput([IMG, IMG], ir_image=IMG, infrared_on=False))
        assert v.is_live is True and v.infrared_ignored is True and hook.seen == []

    def test_switch_on_failed_infrared_overrides_a_pass(self):
        """
        @tc TC-API03-005-J01
        @story US-API03-005
        """
        v = checker(Hook(fail=True)).check(LivenessInput([IMG, IMG], ir_image=IMG, infrared_on=True))
        assert (v.is_live, v.code, v.tier) == (False, "IR_FLAT_SURFACE_SPOOF", "infrared")

    def test_switch_on_without_a_hook_fails_closed(self):
        """
        @tc TC-API03-005-P01
        @story US-API03-005
        """
        with pytest.raises(ServiceUnavailableException):
            checker().check(LivenessInput([IMG, IMG], ir_image=IMG, infrared_on=True))


class TestSpoofRejected:
    """
    @class TestSpoofRejected
    @story US-API03-003
    @subtask ST-API03-003-BE-05
    In plain words: the tests of the spoof refusal.
    """

    def test_code_status_and_neutral_text(self):
        """
        @tc TC-API03-003-P02
        @story US-API03-003
        @owasp A05 AC-SEC-API-03-17
        """
        exc = SpoofRejectedException("PLANAR_MOTION_SPOOF_DETECTED")
        assert (exc.code, exc.http_status, exc.hint) == ("PLANAR_MOTION_SPOOF_DETECTED", 422, "Please show a live face.")
        assert str(exc) == "PLANAR_MOTION_SPOOF_DETECTED" and "planar" not in exc.message.lower()
