"""
@file     libs/liveness/policies/test_nose_and_flash_rules.py
@module   Device API: live person
@description
  Tests of rules 8 and 9 of the burst check (R114): a flat nose and a face that does not react to the flash colours.
  In plain words: a flat picture and a face that stays the same colour are refused when the score is not clearly real; a round head, an unmeasured signal, a clear score and the off switch are never touched.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R114)
@lld-synced v0.2
@status   built
@story    US-API03-021
@subtask  ST-API03-021-BE-02
"""
import pytest

from config.liveness import LivenessSettings
from libs.liveness import BurstDecisionPolicy, BurstScores
from libs.ml_runtime import BurstSignals

POLICY = BurstDecisionPolicy(LivenessSettings())
REAL = BurstSignals(face_change=0.7, rigidity=0.3, flow_speed=0.4, landmark_motion=0.01, glare=0.01)
MID = BurstScores(0.75, 0.7, 1.0)


def sig(**change):
    return BurstSignals(**{**REAL.__dict__, **change})


class TestFlatNose:
    def test_a_flat_nose_with_a_moving_face_is_refused(self):
        """@tc TC-API03-021-J01"""
        decision = POLICY.decide(MID, sig(parallax=0.01, parallax_measured=True))
        assert decision.code == "PLANAR_MOTION_SPOOF_DETECTED" and decision.rule == 8

    @pytest.mark.parametrize("change", [dict(parallax=0.08, parallax_measured=True), dict(parallax=0.0, parallax_measured=False)])
    def test_a_round_head_or_an_unmeasured_signal_is_not_refused(self, change):
        """@tc TC-API03-021-J02"""
        assert POLICY.decide(MID, sig(**change)).code is None

    def test_a_clearly_real_score_and_the_off_switch_are_never_refused(self):
        """@tc TC-API03-021-J03"""
        flat = sig(parallax=0.0, parallax_measured=True)
        assert POLICY.decide(BurstScores(0.9, 0.8, 1.0), flat).code is None
        assert BurstDecisionPolicy(LivenessSettings(parallax_enabled=False)).decide(MID, flat).code is None


class TestFlashResponse:
    def test_a_face_that_does_not_take_the_flash_colour_is_refused(self):
        """@tc TC-API03-021-J04"""
        decision = POLICY.decide(MID, sig(flash_response=0.0, flash_measured=True))
        assert decision.code == "SCREEN_GLARE_SPOOF_SUSPECTED" and decision.rule == 9

    @pytest.mark.parametrize("change", [dict(flash_response=0.02, flash_measured=True), dict(flash_response=0.0, flash_measured=False)])
    def test_a_responding_face_or_an_unmeasured_signal_is_not_refused(self, change):
        """@tc TC-API03-021-J05"""
        assert POLICY.decide(MID, sig(**change)).code is None

    def test_a_clearly_real_score_and_the_off_switch_are_never_refused(self):
        """@tc TC-API03-021-J06"""
        dull = sig(flash_response=-0.01, flash_measured=True)
        assert POLICY.decide(BurstScores(0.9, 0.8, 1.0), dull).code is None
        assert BurstDecisionPolicy(LivenessSettings(flash_check_enabled=False)).decide(MID, dull).code is None
