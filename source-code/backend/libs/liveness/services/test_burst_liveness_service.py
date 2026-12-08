

import pytest

from libs.common import InvalidRequestException
from libs.liveness.ports.live_person_check_port import LivenessInput
from libs.liveness.services.burst_liveness_service import BurstLivenessService
from libs.ml_runtime import BurstSignals, DecodedImage, ModelScore

MOVING = BurstSignals(face_change=2.0, rigidity=0.3, flow_speed=0.02, landmark_motion=0.02, glare=0.0)
FROZEN = BurstSignals(face_change=0.0, rigidity=0.3, flow_speed=0.0, landmark_motion=0.0, glare=0.0)


class Model:
    def __init__(self, *scores: float) -> None:
        self.scores, self.calls = list(scores), 0

    def score(self, image):
        value = self.scores[self.calls % len(self.scores)]
        self.calls += 1
        return ModelScore(value, value >= 0.58)


class Signals:
    def __init__(self, signals: BurstSignals = MOVING) -> None:
        self.signals, self.calls = signals, 0

    def burst_signals(self, images):
        self.calls += 1
        return self.signals


def photos(count: int) -> LivenessInput:
    return LivenessInput([DecodedImage(10, 10, None)] * count)


class TestBurstLiveness:
    """
    @class TestBurstLiveness
    @story US-API03-002
    @subtask ST-API03-002-BE-10
    In plain words: the tests of the burst check.
    """

    def test_two_to_five_frames(self):
        """
        @tc TC-API03-002-J01
        @story US-API03-002
        """
        service = BurstLivenessService(Model(0.9), Signals())
        for count in (2, 3, 5):
            assert service.check(photos(count)).is_live is True
        for count in (0, 1, 6):
            with pytest.raises(InvalidRequestException):
                service.check(photos(count))

    def test_majority_of_photos(self):
        """
        @tc TC-API03-002-J02
        @story US-API03-002
        """
        assert BurstLivenessService(Model(0.9, 0.9, 0.2), Signals()).check(photos(3)).is_live is False  # lowest photo and share too low
        assert BurstLivenessService(Model(0.9, 0.9, 0.9), Signals()).check(photos(3)).is_live is True

    def test_burst_is_default(self):
        """
        @tc TC-API03-002-J03
        @story US-API03-002
        """
        verdict = BurstLivenessService(Model(0.9), Signals()).check(photos(3))
        assert verdict.tier == "burst" and verdict.weaker_tier is False
        challenge = BurstLivenessService(Model(0.9), Signals()).check(LivenessInput(photos(3).images, challenge_used=True))
        assert challenge.code == "LIVE_CHALLENGE_FLOW_VERIFIED" and verdict.code == "LIVE_MULTI_FRAME_VERIFIED"

    def test_tier_and_score_in_verdict(self):
        """
        @tc TC-API03-002-J04
        @story US-API03-002
        """
        verdict = BurstLivenessService(Model(0.8, 1.0), Signals()).check(photos(2))
        assert verdict.tier == "burst" and verdict.score == pytest.approx(0.9)
        frozen = BurstLivenessService(Model(0.9), Signals(FROZEN)).check(photos(3))
        assert frozen.is_live is False and frozen.code == "STATIC_REPLAY_DETECTED" and frozen.signals["rule"] == 1.0
