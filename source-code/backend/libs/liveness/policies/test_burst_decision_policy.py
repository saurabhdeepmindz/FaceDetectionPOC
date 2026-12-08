"""
@file     libs/liveness/policies/test_burst_decision_policy.py
@module   Device API: live person
@description
  Tests of the five burst rules.
  In plain words: each rule fires on its own signals, the first one wins, a real person passes.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/policies/test_burst_decision_policy.py
@lld-synced v0.1
@status   built
@story    US-API03-003
@subtask  ST-API03-003-BE-05
"""

import pytest

from config.liveness import LivenessSettings
from libs.liveness import BurstDecisionPolicy, BurstScores
from libs.ml_runtime import BurstSignals

POLICY = BurstDecisionPolicy(LivenessSettings())
GOOD_SCORES = BurstScores(0.9, 0.8, 1.0)
GOOD_SIGNALS = BurstSignals(face_change=0.7, rigidity=0.3, flow_speed=0.4, landmark_motion=0.01, glare=0.01)


def sig(**change):
    return BurstSignals(**{**GOOD_SIGNALS.__dict__, **change})


class TestBurstDecisionPolicy:
    """
    @class TestBurstDecisionPolicy
    @story US-API03-003
    @subtask ST-API03-003-BE-05
    In plain words: the tests of the burst rules.
    """

    def test_real_person_passes(self):
        """
        @tc TC-API03-003-J01
        @story US-API03-003
        """
        assert POLICY.decide(GOOD_SCORES, GOOD_SIGNALS).code is None

    @pytest.mark.parametrize(("scores", "signals", "code", "rule"), [
        (GOOD_SCORES, sig(face_change=0.44), "STATIC_REPLAY_DETECTED", 1),
        (BurstScores(0.57, 0.6, 1.0), GOOD_SIGNALS, "SPOOF_DETECTED_MULTI_FRAME_PAD", 2),
        (BurstScores(0.9, 0.41, 1.0), GOOD_SIGNALS, "SPOOF_DETECTED_MULTI_FRAME_PAD", 2),
        (BurstScores(0.9, 0.8, 0.4), GOOD_SIGNALS, "SPOOF_DETECTED_MULTI_FRAME_PAD", 2),
        (BurstScores(0.8, 0.7, 1.0), sig(rigidity=0.88, flow_speed=1.2), "PLANAR_MOTION_SPOOF_DETECTED", 3),
        (BurstScores(0.7, 0.7, 1.0), sig(landmark_motion=0.002, glare=0.09), "BORDERLINE_LOW_MOTION_SPOOF", 4),
        (BurstScores(0.71, 0.7, 1.0), sig(glare=0.15, landmark_motion=0.01), "SCREEN_GLARE_SPOOF_SUSPECTED", 5),
    ])
    def test_each_rule_fires_on_its_own_signals(self, scores, signals, code, rule):
        """
        @tc TC-API03-003-P01
        @story US-API03-003
        """
        decision = POLICY.decide(scores, signals)
        assert (decision.code, decision.rule) == (code, rule)

    def test_boundaries_do_not_fire(self):
        """
        @tc TC-API03-003-J03
        @story US-API03-003
        """
        assert POLICY.decide(BurstScores(0.58, 0.42, 0.5), sig(face_change=0.45)).code is None
        assert POLICY.decide(BurstScores(0.86, 0.8, 1.0), sig(rigidity=0.9, flow_speed=2.0)).code is None  # rule 3 needs mean below 0.85... 0.86 passes

    def test_first_rule_wins(self):
        """
        @tc TC-API03-003-P03
        @story US-API03-003
        """
        both = POLICY.decide(BurstScores(0.2, 0.1, 0.0), sig(face_change=0.1, glare=0.5))
        assert both.rule == 1

    def test_settings_drive_the_rules(self):
        """
        @tc -
        @story US-API03-003
        """
        strict = BurstDecisionPolicy(LivenessSettings(rule1_min_face_change=0.8))
        assert strict.decide(GOOD_SCORES, GOOD_SIGNALS).code == "STATIC_REPLAY_DETECTED"
