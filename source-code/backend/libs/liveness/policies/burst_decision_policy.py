"""
@file     libs/liveness/policies/burst_decision_policy.py
@module   Device API: live person
@description
  The five ordered decision rules of the burst check; the first that fires decides.
  In plain words: frozen frames, appearance, flat rigid motion, borderline and still, screen glare; every number is a setting.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/policies/burst_decision_policy.py
@lld-synced v0.1
@status   built
@story    US-API03-003
@subtask  ST-API03-003-BE-04
@owasp   A02 AC-SEC-API-03-17
"""

from dataclasses import dataclass

from config.liveness import LivenessSettings
from libs.ml_runtime import BurstSignals


@dataclass(frozen=True)
class BurstScores:
    """The scores of a burst: the mean real score, the lowest one and the share of photos labelled real."""

    mean: float
    lowest: float
    real_share: float


@dataclass(frozen=True)
class BurstDecision:
    """`code` is None when no rule fired (the person is live); otherwise the reason code of the rule."""

    code: str | None
    rule: int | None = None


class BurstDecisionPolicy:
    """
    @class BurstDecisionPolicy
    @story US-API03-003
    @subtask ST-API03-003-BE-04
    @owasp A02 AC-SEC-API-03-17
    In plain words: `decide(scores, signals)` applies rules 1 to 5 in order. Values come from `LivenessSettings`; a caller cannot change one.
    The reason code names the rule only; the numbers stay in the log and in administrator-scope replies.
    @dependencies LivenessSettings
    Class RTM: US-API03-003 | ST-API03-003-BE-04 | no contract | A02 AC-SEC-API-03-17
    """

    def __init__(self, settings: LivenessSettings | None = None) -> None:
        self._s = settings or LivenessSettings()

    def decide(self, scores: BurstScores, signals: BurstSignals) -> BurstDecision:
        """
        @method BurstDecisionPolicy.decide
        @story US-API03-003
        """
        for number, rule in enumerate((self._rule_frozen, self._rule_appearance, self._rule_planar, self._rule_borderline, self._rule_glare), 1):
            code = rule(scores, signals)
            if code is not None:
                return BurstDecision(code, number)
        return BurstDecision(None)

    def _rule_frozen(self, scores: BurstScores, signals: BurstSignals) -> str | None:
        """
        @method BurstDecisionPolicy._rule_frozen
        @story US-API03-003
        Rule 1: the largest pixel change inside the face is below the limit.
        """
        return "STATIC_REPLAY_DETECTED" if signals.face_change < self._s.rule1_min_face_change else None

    def _rule_appearance(self, scores: BurstScores, signals: BurstSignals) -> str | None:
        """
        @method BurstDecisionPolicy._rule_appearance
        @story US-API03-003
        Rule 2: mean below the limit, or any photo below its limit, or too few photos labelled real.
        """
        s = self._s
        bad = scores.mean < s.rule2_mean_min or scores.lowest < s.rule2_photo_min or scores.real_share < s.rule2_real_share_min
        return "SPOOF_DETECTED_MULTI_FRAME_PAD" if bad else None

    def _rule_planar(self, scores: BurstScores, signals: BurstSignals) -> str | None:
        """
        @method BurstDecisionPolicy._rule_planar
        @story US-API03-003
        Rule 3: rigid and fast face flow with a score that is not clearly real.
        """
        s = self._s
        flat = signals.rigidity >= s.rule3_rigidity_min and signals.flow_speed >= s.rule3_flow_min and scores.mean < s.rule3_mean_max
        return "PLANAR_MOTION_SPOOF_DETECTED" if flat else None

    def _rule_borderline(self, scores: BurstScores, signals: BurstSignals) -> str | None:
        """
        @method BurstDecisionPolicy._rule_borderline
        @story US-API03-003
        Rule 4: a borderline score with almost no landmark movement and some glare.
        """
        s = self._s
        still = s.rule4_score_low <= scores.mean <= s.rule4_score_high and signals.landmark_motion < s.rule4_landmark_max and signals.glare > s.rule4_glare_min
        return "BORDERLINE_LOW_MOTION_SPOOF" if still else None

    def _rule_glare(self, scores: BurstScores, signals: BurstSignals) -> str | None:
        """
        @method BurstDecisionPolicy._rule_glare
        @story US-API03-003
        Rule 5: a low-ish score with strong glare.
        """
        s = self._s
        return "SCREEN_GLARE_SPOOF_SUSPECTED" if scores.mean < s.rule5_mean_max and signals.glare > s.rule5_glare_min else None
