

import pytest

from libs.common import InvalidRequestException
from libs.liveness.ports.live_person_check_port import LivenessInput
from libs.liveness.services.single_photo_liveness_service import SinglePhotoLivenessService
from libs.ml_runtime import DecodedImage, ModelScore


class Model:
    def __init__(self, value: float) -> None:
        self.value = value

    def score(self, image):
        return ModelScore(self.value, self.value >= 0.58)


def one() -> LivenessInput:
    return LivenessInput([DecodedImage(10, 10, None)])


class TestSinglePhotoLiveness:
    """
    @class TestSinglePhotoLiveness
    @story US-API03-004
    @subtask ST-API03-004-BE-02
    In plain words: the tests of the one-photo check.
    """

    def test_passes_at_058(self):
        """
        @tc TC-API03-004-J01
        @story US-API03-004
        """
        assert SinglePhotoLivenessService(Model(0.58)).check(one()).is_live is True
        assert SinglePhotoLivenessService(Model(0.5799)).check(one()).is_live is False

    def test_print_or_screen_refused(self):
        """
        @tc TC-API03-004-J02
        @story US-API03-004
        """
        verdict = SinglePhotoLivenessService(Model(0.1)).check(one())
        assert verdict.is_live is False and verdict.code == "SPOOF_DETECTED_PASSIVE_PAD"

    def test_marked_weaker_tier(self):
        """
        @tc TC-API03-004-J03
        @story US-API03-004
        """
        for value in (0.9, 0.1):
            verdict = SinglePhotoLivenessService(Model(value)).check(one())
            assert verdict.tier == "single" and verdict.weaker_tier is True
        for count in (0, 2):
            with pytest.raises(InvalidRequestException):
                SinglePhotoLivenessService(Model(0.9)).check(LivenessInput([DecodedImage(1, 1, None)] * count))
