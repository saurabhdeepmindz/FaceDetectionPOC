"""
@file     libs/liveness/policies/test_surround_rules.py
@module   Device API: live person
@description
  Tests of rules 6 and 7 of the burst check (R109): a face that moves together with its border, and a repeating screen pattern.
  In plain words: a held photo that bends a little, or a screen photographed again, is refused; a real head and a clearly real score are never touched.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R109)
@lld-synced v0.2
@status   built
@story    US-API03-020
@subtask  ST-API03-020-BE-02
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


class TestMovesWithBorder:
    def test_a_bent_held_photo_is_refused_where_rule_3_alone_would_pass_it(self):
        """@tc TC-API03-020-J01"""
        bent = sig(rigidity=0.82, flow_speed=2.0, ring_ratio=0.95)
        assert bent.rigidity < LivenessSettings().rule3_rigidity_min  # rule 3 does not fire
        decision = POLICY.decide(MID, bent)
        assert decision.code == "PLANAR_MOTION_SPOOF_DETECTED" and decision.rule == 6

    @pytest.mark.parametrize("change", [dict(ring_ratio=0.5), dict(rigidity=0.7), dict(flow_speed=0.8), dict(ring_ratio=0.0)])
    def test_one_signal_short_of_the_limit_does_not_fire(self, change):
        """@tc TC-API03-020-J02"""
        base = dict(rigidity=0.82, flow_speed=2.0, ring_ratio=0.95)
        assert POLICY.decide(MID, sig(**{**base, **change})).code is None

    def test_a_clearly_real_score_is_never_refused_by_it(self):
        """@tc TC-API03-020-J03"""
        assert POLICY.decide(BurstScores(0.9, 0.8, 1.0), sig(rigidity=0.82, flow_speed=2.0, ring_ratio=0.95)).code is None

    def test_it_can_be_switched_off(self):
        """@tc TC-API03-020-J04"""
        off = BurstDecisionPolicy(LivenessSettings(surround_rules_enabled=False))
        assert off.decide(MID, sig(rigidity=0.82, flow_speed=2.0, ring_ratio=0.95, moire=500.0)).code is None


class TestRepeatingPattern:
    def test_a_strong_pattern_is_refused_as_a_screen(self):
        """@tc TC-API03-020-J05"""
        decision = POLICY.decide(MID, sig(moire=120.0))
        assert decision.code == "SCREEN_GLARE_SPOOF_SUSPECTED" and decision.rule == 7

    def test_a_natural_level_and_a_clear_score_pass(self):
        """@tc TC-API03-020-J06"""
        assert POLICY.decide(MID, sig(moire=15.0)).code is None
        assert POLICY.decide(BurstScores(0.9, 0.8, 1.0), sig(moire=500.0)).code is None

    def test_the_two_new_refusals_never_become_a_challenge_for_a_low_score_but_the_screen_one_can_for_a_borderline_one(self):
        """@tc TC-API03-020-J07"""
        assert POLICY.decide(BurstScores(0.30, 0.2, 0.5), sig(moire=120.0), allow_challenge=True).code != "HEAD_TURN_CHALLENGE_REQUIRED"
        assert POLICY.decide(MID, sig(moire=120.0), allow_challenge=True).code == "HEAD_TURN_CHALLENGE_REQUIRED"
        assert POLICY.decide(MID, sig(rigidity=0.82, flow_speed=2.0, ring_ratio=0.95), allow_challenge=True).code == "PLANAR_MOTION_SPOOF_DETECTED"

    def test_the_order_of_the_earlier_rules_is_unchanged(self):
        """@tc TC-API03-020-S01"""
        assert POLICY.decide(MID, sig(face_change=0.0, moire=500.0)).rule == 1
        assert POLICY.decide(BurstScores(0.70, 0.7, 1.0), sig(glare=0.5, moire=500.0)).rule == 5
