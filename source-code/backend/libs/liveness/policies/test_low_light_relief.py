"""
@file     libs/liveness/policies/test_low_light_relief.py
@module   Device API: live person
@description
  Tests of the dim-face relief of the appearance rule, of the single photo line and of the burst service flag.
  In plain words: a dim face may score a little lower and still pass, never below the floor, and a still photo or a flat rigid motion is not forgiven.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R104)
@lld-synced v0.2
@status   built
@story    US-API03-017
@subtask  ST-API03-017-BE-03
"""
import numpy
import pytest

from config.liveness import LivenessSettings
from libs.liveness import BurstDecisionPolicy, BurstLivenessService, BurstScores, LivenessInput, SinglePhotoLivenessService
from libs.ml_runtime import BurstSignals, DecodedImage, ModelScore

S = LivenessSettings()
POLICY = BurstDecisionPolicy(S)
GOOD = BurstSignals(face_change=0.7, rigidity=0.3, flow_speed=0.4, landmark_motion=0.01, glare=0.01)
PIC = DecodedImage(8, 8, numpy.zeros((8, 8, 3), dtype=numpy.uint8))


class TestAppearanceRelief:
    def test_a_dim_burst_just_under_the_line_passes_but_a_bright_one_does_not(self):
        """@tc TC-API03-017-P09"""
        mean = S.rule2_mean_min - 0.05
        assert POLICY.decide(BurstScores(mean, 0.8, 1.0, dim=False), GOOD).code == "SPOOF_DETECTED_MULTI_FRAME_PAD"
        assert POLICY.decide(BurstScores(mean, 0.8, 1.0, dim=True), GOOD).code is None

    def test_the_relief_stops_at_the_floor(self):
        """@tc TC-API03-017-S04"""
        assert POLICY.decide(BurstScores(S.low_light_mean_floor - 0.01, 0.8, 1.0, dim=True), GOOD).code == "SPOOF_DETECTED_MULTI_FRAME_PAD"
        assert POLICY.decide(BurstScores(0.9, S.low_light_photo_floor - 0.01, 1.0, dim=True), GOOD).code == "SPOOF_DETECTED_MULTI_FRAME_PAD"

    def test_the_share_of_photos_labelled_real_is_not_relieved(self):
        """@tc TC-API03-017-S05"""
        assert POLICY.decide(BurstScores(0.9, 0.8, S.rule2_real_share_min - 0.1, dim=True), GOOD).code == "SPOOF_DETECTED_MULTI_FRAME_PAD"

    def test_a_still_photo_and_a_flat_rigid_motion_are_not_forgiven_in_the_dark(self):
        """@tc TC-API03-017-S06"""
        dim = BurstScores(0.9, 0.8, 1.0, dim=True)
        assert POLICY.decide(dim, BurstSignals(face_change=0.0, rigidity=0.3, flow_speed=0.4, landmark_motion=0.01, glare=0.01)).code == "STATIC_REPLAY_DETECTED"
        assert POLICY.decide(BurstScores(0.7, 0.8, 1.0, dim=True), BurstSignals(face_change=0.7, rigidity=0.95, flow_speed=3.0, landmark_motion=0.01, glare=0.01)).code == "PLANAR_MOTION_SPOOF_DETECTED"

    def test_glare_and_borderline_rules_are_not_relieved(self):
        """@tc TC-API03-017-S07"""
        glare = BurstSignals(face_change=0.7, rigidity=0.3, flow_speed=0.4, landmark_motion=0.01, glare=0.5)
        assert POLICY.decide(BurstScores(0.7, 0.7, 1.0, dim=True), glare).code == "SCREEN_GLARE_SPOOF_SUSPECTED"

    def test_a_lower_saved_mark_is_never_raised_by_the_relief(self):
        """@tc TC-API03-017-P10"""
        assert POLICY.relieved(0.40, 0.40, True) == (0.40, pytest.approx(0.34))  # the mean mark 0.40 is under the floor 0.45, so it stays 0.40
        assert POLICY.relieved(0.60, 0.42, True) == (pytest.approx(0.53), pytest.approx(0.36))
        assert POLICY.relieved(0.60, 0.42, False) == (0.60, 0.42)

    def test_the_relief_can_be_switched_off(self):
        """@tc TC-API03-017-P11"""
        off = BurstDecisionPolicy(LivenessSettings(low_light_enabled=False))
        assert off.decide(BurstScores(S.rule2_mean_min - 0.05, 0.8, 1.0, dim=True), GOOD).code == "SPOOF_DETECTED_MULTI_FRAME_PAD"

    def test_the_settings_are_held_in_range(self):
        """@tc TC-API03-017-S08"""
        with pytest.raises(ValueError):
            LivenessSettings(low_light_mean_relief=0.9)
        with pytest.raises(ValueError):
            LivenessSettings(low_light_face_brightness=5.0)


class ScriptedModel:
    def __init__(self, *scores: ModelScore):
        self._scores = list(scores)

    def score(self, image):
        return self._scores.pop(0)


class FlatSignals:
    def burst_signals(self, images):
        return GOOD


class TestServices:
    def test_a_single_dim_photo_passes_a_little_under_the_line(self):
        """@tc TC-API03-017-P12"""
        just = S.single_pass_min - 0.05
        dim = SinglePhotoLivenessService(ScriptedModel(ModelScore(just, True, low_light=True))).check(LivenessInput([PIC]))
        bright = SinglePhotoLivenessService(ScriptedModel(ModelScore(just, True))).check(LivenessInput([PIC]))
        assert dim.is_live is True and dim.signals["low_light"] == 1.0
        assert bright.is_live is False and bright.code == "SPOOF_DETECTED_PASSIVE_PAD"

    def test_a_single_dim_photo_far_under_the_line_is_refused(self):
        """@tc TC-API03-017-S09"""
        assert SinglePhotoLivenessService(ScriptedModel(ModelScore(0.3, False, low_light=True))).check(LivenessInput([PIC])).is_live is False

    def test_the_burst_service_flags_a_dim_burst_and_reports_it(self):
        """@tc TC-API03-017-P13"""
        scores = [ModelScore(S.rule2_mean_min - 0.04, True, low_light=True)] * 3
        verdict = BurstLivenessService(ScriptedModel(*scores), FlatSignals()).check(LivenessInput([PIC, PIC, PIC]))
        assert verdict.is_live is True and verdict.signals["low_light"] == 1.0

    def test_one_dim_photo_in_three_does_not_make_the_burst_dim(self):
        """@tc TC-API03-017-P14"""
        low = S.rule2_mean_min - 0.04
        scores = [ModelScore(low, True, low_light=True), ModelScore(low, True), ModelScore(low, True)]
        verdict = BurstLivenessService(ScriptedModel(*scores), FlatSignals()).check(LivenessInput([PIC, PIC, PIC]))
        assert verdict.is_live is False and verdict.signals["low_light"] == 0.0
