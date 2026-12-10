"""
@file     libs/liveness/policies/test_pass_mark.py
@module   Live-person check
@description  The tenant's saved pass mark is the line of a single photo and the mean line of rule 2 of a burst; with no saved mark the platform limits apply; the other rules keep their limits.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN06-004
@subtask  ST-TEN06-001-BE-08
"""
from config.liveness import LivenessSettings
from libs.liveness import BurstDecisionPolicy, BurstScores
from libs.liveness.ports.live_person_check_port import LivenessInput
from libs.liveness.services.single_photo_liveness_service import SinglePhotoLivenessService
from libs.ml_runtime import BurstSignals, DecodedImage, ModelScore

SIGNALS = BurstSignals(face_change=0.7, rigidity=0.3, flow_speed=0.4, landmark_motion=0.01, glare=0.01)


class Model:
    def __init__(self, value: float) -> None:
        self.value = value

    def score(self, image):
        return ModelScore(real_score=self.value, labelled_real=True)


def single(score: float, pass_mark=None):
    image = DecodedImage(pixels=object(), width=1, height=1)
    return SinglePhotoLivenessService(Model(score)).check(LivenessInput([image], pass_mark=pass_mark))


class TestSinglePhotoPassMark:
    def test_no_saved_mark_keeps_the_platform_line_058(self):
        """@tc TC-TEN06-004-P50"""
        assert single(0.70).is_live and not single(0.50).is_live

    def test_a_saved_stricter_mark_refuses_a_score_that_passed_before(self):
        """@tc TC-TEN06-004-P51 (Asha scores 0.70: passes at 0.58, refused at 0.75)"""
        assert single(0.70, 0.58).is_live
        refused = single(0.70, 0.75)
        assert not refused.is_live and refused.code == "SPOOF_DETECTED_PASSIVE_PAD"

    def test_the_line_is_inclusive(self):
        """@tc TC-TEN06-004-P52"""
        assert single(0.75, 0.75).is_live


class TestBurstPassMark:
    def test_the_mean_line_of_rule_2_follows_the_saved_mark(self):
        """@tc TC-TEN06-004-P53"""
        policy = BurstDecisionPolicy(LivenessSettings())
        scores = BurstScores(mean=0.70, lowest=0.60, real_share=1.0)
        assert policy.decide(scores, SIGNALS).code is None
        assert policy.decide(scores, SIGNALS, 0.58).code is None
        decision = policy.decide(scores, SIGNALS, 0.75)
        assert decision.code == "SPOOF_DETECTED_MULTI_FRAME_PAD" and decision.rule == 2

    def test_the_other_limits_of_rule_2_and_the_other_rules_are_not_moved(self):
        """@tc TC-TEN06-004-S50"""
        policy = BurstDecisionPolicy(LivenessSettings())
        low_photo = BurstScores(mean=0.9, lowest=0.30, real_share=1.0)
        assert policy.decide(low_photo, SIGNALS, 0.58).code == "SPOOF_DETECTED_MULTI_FRAME_PAD"  # the lowest-photo limit still applies
        frozen = BurstSignals(face_change=0.0, rigidity=0.3, flow_speed=0.4, landmark_motion=0.01, glare=0.01)
        assert policy.decide(BurstScores(0.95, 0.9, 1.0), frozen, 0.58).code == "STATIC_REPLAY_DETECTED"
