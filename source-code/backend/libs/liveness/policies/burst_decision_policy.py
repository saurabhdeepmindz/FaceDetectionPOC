"""
@file     libs/liveness/policies/burst_decision_policy.py
@module   Device API: live person
@description
  The five ordered decision rules of the burst check; the first that fires decides.
  In plain words: frozen frames, appearance, flat rigid motion, borderline and still, screen glare, moves with its border, repeating pattern; every number is a setting.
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


HEAD_TURN_REQUIRED = "HEAD_TURN_CHALLENGE_REQUIRED"
CHALLENGEABLE = frozenset({"SPOOF_DETECTED_MULTI_FRAME_PAD", "BORDERLINE_LOW_MOTION_SPOOF", "SCREEN_GLARE_SPOOF_SUSPECTED"})  # the borderline refusals


@dataclass(frozen=True)
class BurstScores:
    """The scores of a burst: the mean real score, the lowest one and the share of photos labelled real."""

    mean: float
    lowest: float
    real_share: float
    dim: bool = False  # R104: most photos had a dim face (brightened before scoring)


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
    In plain words: `decide(scores, signals)` applies rules 1 to 9 in order. Values come from `LivenessSettings`; a caller cannot change one.
    The reason code names the rule only; the numbers stay in the log and in administrator-scope replies.
    @dependencies LivenessSettings
    Class RTM: US-API03-003 | ST-API03-003-BE-04 | no contract | A02 AC-SEC-API-03-17
    """

    def __init__(self, settings: LivenessSettings | None = None) -> None:
        self._s = settings or LivenessSettings()

    def decide(self, scores: BurstScores, signals: BurstSignals, pass_mark: float | None = None, allow_challenge: bool = False) -> BurstDecision:
        """
        @method BurstDecisionPolicy.decide
        @story US-API03-003
        """
        for number, rule in enumerate((self._rule_frozen, lambda a, b: self._rule_appearance(a, b, pass_mark), self._rule_planar, self._rule_borderline, self._rule_glare,
                                       self._rule_moves_with_border, self._rule_repeating_pattern, self._rule_flat_nose, self._rule_no_flash_response), 1):
            code = rule(scores, signals)
            if code is not None:
                return BurstDecision(self._softened(code, scores, allow_challenge), number)
        return BurstDecision(None)

    def _softened(self, code: str, scores: BurstScores, allow_challenge: bool) -> str:
        """
        @method BurstDecisionPolicy._softened
        @story US-API03-018
        With the challenge allowed, a refusal of rule 2, 4 or 5 whose mean score is at or above the floor (lower floor for a dim face) becomes
        HEAD_TURN_CHALLENGE_REQUIRED: the person is asked to turn the head once. Rules 1 (frozen frames) and 3 (flat rigid motion) always stay refusals,
        and so does any burst under the floor.
        """
        s = self._s
        if not (allow_challenge and s.head_turn_enabled) or code not in CHALLENGEABLE:
            return code
        floor = s.head_turn_floor_dim if scores.dim else s.head_turn_floor
        return HEAD_TURN_REQUIRED if scores.mean >= floor else code

    def relieved(self, mean_min: float, photo_min: float, dim: bool) -> tuple[float, float]:
        """
        @method BurstDecisionPolicy.relieved
        @story US-API03-017
        In a dim face the two appearance limits drop by the set relief but never below their floors, and never above the limit that was given
        (a tenant that saved a lower mark keeps it). Off when `low_light_enabled` is False. Rules 1, 3, 4 and 5 are not relieved.
        """
        s = self._s
        if not (dim and s.low_light_enabled):
            return mean_min, photo_min
        return min(mean_min, max(s.low_light_mean_floor, mean_min - s.low_light_mean_relief)), min(photo_min, max(s.low_light_photo_floor, photo_min - s.low_light_photo_relief))

    def _rule_frozen(self, scores: BurstScores, signals: BurstSignals) -> str | None:
        """
        @method BurstDecisionPolicy._rule_frozen
        @story US-API03-003
        Rule 1: the largest pixel change inside the face is below the limit.
        """
        return "STATIC_REPLAY_DETECTED" if signals.face_change < self._s.rule1_min_face_change else None

    def _rule_appearance(self, scores: BurstScores, signals: BurstSignals, pass_mark: float | None = None) -> str | None:
        """
        @method BurstDecisionPolicy._rule_appearance
        @story US-API03-003
        Rule 2: mean below the limit (the tenant's saved pass mark, else the platform setting), or any photo below its limit, or too few photos labelled real.
        """
        s = self._s
        mean_min, photo_min = self.relieved(pass_mark if pass_mark is not None else s.rule2_mean_min, s.rule2_photo_min, scores.dim)
        bad = scores.mean < mean_min or scores.lowest < photo_min or scores.real_share < s.rule2_real_share_min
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

    def _rule_moves_with_border(self, scores: BurstScores, signals: BurstSignals) -> str | None:
        """
        @method BurstDecisionPolicy._rule_moves_with_border
        @story US-API03-020
        Rule 6: the face area and the band around it move together (a held photo or phone, even a slightly bent one that rule 3 lets through), fast enough to count,
        and the score is not clearly real. Same reason code as rule 3.
        """
        s = self._s
        held = (s.surround_rules_enabled and signals.ring_ratio >= s.rule6_ring_ratio_min and signals.rigidity >= s.rule6_rigidity_min
                and signals.flow_speed >= s.rule6_flow_min and scores.mean < s.rule3_mean_max)
        return "PLANAR_MOTION_SPOOF_DETECTED" if held else None

    def _rule_repeating_pattern(self, scores: BurstScores, signals: BurstSignals) -> str | None:
        """
        @method BurstDecisionPolicy._rule_repeating_pattern
        @story US-API03-020
        Rule 7: a strong repeating pattern in every photo (the pixel grid of a screen photographed again) and a score that is not clearly real. Same reason code as rule 5.
        """
        s = self._s
        return "SCREEN_GLARE_SPOOF_SUSPECTED" if s.surround_rules_enabled and signals.moire >= s.rule7_moire_min and scores.mean < s.rule3_mean_max else None

    def _rule_flat_nose(self, scores: BurstScores, signals: BurstSignals) -> str | None:
        """
        @method BurstDecisionPolicy._rule_flat_nose
        @story US-API03-021
        Rule 8: the face moved between photos (at least `parallax_min_motion` of the eye distance) but the nose moved only as the flat eye and mouth points say (below
        `rule8_parallax_min`), and the score is not clearly real. A flat picture does that; a round head does not. Same reason code as rule 3. Not measured: no refusal.
        """
        s = self._s
        flat = (s.parallax_enabled and signals.parallax_measured and signals.parallax < s.rule8_parallax_min and scores.mean < s.rule3_mean_max)
        return "PLANAR_MOTION_SPOOF_DETECTED" if flat else None

    def _rule_no_flash_response(self, scores: BurstScores, signals: BurstSignals) -> str | None:
        """
        @method BurstDecisionPolicy._rule_no_flash_response
        @story US-API03-021
        Rule 9: the challenge asked for flash colours, one photo was taken per colour, and the face did not take on the colour shown (below `rule9_flash_response_min`),
        and the score is not clearly real. Same reason code as rule 5. Only runs when the colours were asked for, so a terminal that does not flash never meets it.
        """
        s = self._s
        dull = s.flash_check_enabled and signals.flash_measured and signals.flash_response < s.rule9_flash_response_min and scores.mean < s.rule3_mean_max
        return "SCREEN_GLARE_SPOOF_SUSPECTED" if dull else None

    def _rule_glare(self, scores: BurstScores, signals: BurstSignals) -> str | None:
        """
        @method BurstDecisionPolicy._rule_glare
        @story US-API03-003
        Rule 5: a low-ish score with strong glare.
        """
        s = self._s
        return "SCREEN_GLARE_SPOOF_SUSPECTED" if scores.mean < s.rule5_mean_max and signals.glare > s.rule5_glare_min else None
