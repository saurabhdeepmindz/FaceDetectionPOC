"""
@file     libs/liveness/policies/test_head_turn_policy.py
@module   Device API: live person
@description
  Tests of the head-turn outcome of the burst decision policy.
  In plain words: a borderline burst is asked to turn the head, a frozen or flat-moving one is refused, and the switch and the floors hold.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R106)
@lld-synced v0.2
@status   built
@story    US-API03-018
@subtask  ST-API03-018-BE-08
"""

import pytest

from config.liveness import LivenessSettings
from libs.liveness import BurstDecisionPolicy, BurstScores
from libs.ml_runtime import BurstSignals

S = LivenessSettings()
POLICY = BurstDecisionPolicy(S)
GOOD = BurstSignals(face_change=0.7, rigidity=0.3, flow_speed=0.4, landmark_motion=0.01, glare=0.01)
CHALLENGE = "HEAD_TURN_CHALLENGE_REQUIRED"


def sig(**change):
    return BurstSignals(**{**GOOD.__dict__, **change})


class TestHeadTurnOutcome:
    def test_a_borderline_appearance_is_asked_to_turn_the_head_only_when_allowed(self):
        """@tc TC-API03-018-P01"""
        scores = BurstScores(0.50, 0.45, 1.0)
        assert POLICY.decide(scores, GOOD).code == "SPOOF_DETECTED_MULTI_FRAME_PAD"
        assert POLICY.decide(scores, GOOD, allow_challenge=True).code == CHALLENGE

    def test_the_borderline_still_and_the_glare_rules_become_the_challenge_too(self):
        """@tc TC-API03-018-P02"""
        still = sig(landmark_motion=0.0001, glare=0.2)
        assert POLICY.decide(BurstScores(0.65, 0.6, 1.0), still).code == "BORDERLINE_LOW_MOTION_SPOOF"
        assert POLICY.decide(BurstScores(0.65, 0.6, 1.0), still, allow_challenge=True).code == CHALLENGE
        glare = sig(glare=0.5)
        assert POLICY.decide(BurstScores(0.70, 0.6, 1.0), glare).code == "SCREEN_GLARE_SPOOF_SUSPECTED"
        assert POLICY.decide(BurstScores(0.70, 0.6, 1.0), glare, allow_challenge=True).code == CHALLENGE

    def test_frozen_frames_and_flat_rigid_motion_are_always_refusals(self):
        """@tc TC-API03-018-S01"""
        assert POLICY.decide(BurstScores(0.9, 0.8, 1.0), sig(face_change=0.0), allow_challenge=True).code == "STATIC_REPLAY_DETECTED"
        assert POLICY.decide(BurstScores(0.70, 0.6, 1.0), sig(rigidity=0.95, flow_speed=3.0), allow_challenge=True).code == "PLANAR_MOTION_SPOOF_DETECTED"

    def test_a_burst_under_the_floor_is_a_refusal_not_a_challenge(self):
        """@tc TC-API03-018-S02"""
        assert POLICY.decide(BurstScores(S.head_turn_floor - 0.01, 0.2, 0.0), GOOD, allow_challenge=True).code == "SPOOF_DETECTED_MULTI_FRAME_PAD"
        assert POLICY.decide(BurstScores(S.head_turn_floor, 0.2, 0.0), GOOD, allow_challenge=True).code == CHALLENGE

    def test_a_dim_face_has_a_lower_floor(self):
        """@tc TC-API03-018-P03"""
        mean = (S.head_turn_floor + S.head_turn_floor_dim) / 2
        assert POLICY.decide(BurstScores(mean, 0.2, 0.0, dim=False), GOOD, allow_challenge=True).code == "SPOOF_DETECTED_MULTI_FRAME_PAD"
        assert POLICY.decide(BurstScores(mean, 0.2, 0.0, dim=True), GOOD, allow_challenge=True).code == CHALLENGE

    def test_a_clear_pass_is_still_a_pass(self):
        """@tc TC-API03-018-P04"""
        assert POLICY.decide(BurstScores(0.9, 0.8, 1.0), GOOD, allow_challenge=True).code is None

    def test_the_challenge_can_be_switched_off(self):
        """@tc TC-API03-018-P05"""
        off = BurstDecisionPolicy(LivenessSettings(head_turn_enabled=False))
        assert off.decide(BurstScores(0.50, 0.45, 1.0), GOOD, allow_challenge=True).code == "SPOOF_DETECTED_MULTI_FRAME_PAD"

    def test_the_settings_are_held_in_range(self):
        """@tc TC-API03-018-S03"""
        for bad in ({"head_turn_life_seconds": 1}, {"head_turn_min_yaw_change": 1.0}, {"head_turn_floor": 0.2, "head_turn_floor_dim": 0.3}):
            with pytest.raises(ValueError):
                LivenessSettings(**bad)
        assert (S.head_turn_enabled, S.head_turn_life_seconds, S.head_turn_min_yaw_change) == (True, 35, 9.0)
