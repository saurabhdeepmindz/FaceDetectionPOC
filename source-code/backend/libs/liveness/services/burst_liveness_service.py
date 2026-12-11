"""
@file     libs/liveness/services/burst_liveness_service.py
@module   Device API: live person
@description
  The burst check (tier 2): scores each photo with both models, measures the signals and applies the nine rules.
  In plain words: 2 to 5 photos; the verdict carries the pass code or the spoof reason; the signals stay for the log and administrator keys.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/burst_liveness_service.py
@lld-synced v0.1
@status   built
@story    US-API03-002
@subtask  ST-API03-002-BE-05
"""

from dataclasses import replace
from typing import Any

from config.liveness import LivenessSettings
from libs.common import BaseApiException, InvalidRequestException
from libs.liveness.enums.live_pass_code_enum import LivePassCode
from libs.liveness.policies.burst_decision_policy import BurstDecisionPolicy, BurstScores
from libs.liveness.ports.live_person_check_port import LivenessInput, LivenessVerdict
from libs.ml_runtime import BurstSignals, BurstSignalsPort, LivePersonModelPort, ModelScore


class BurstLivenessService:
    """
    @class BurstLivenessService
    @story US-API03-002
    @subtask ST-API03-002-BE-05
    In plain words: `check(data)` returns a tier "burst" `LivenessVerdict`. Pass code LIVE_CHALLENGE_FLOW_VERIFIED when a valid challenge
    was used, otherwise LIVE_MULTI_FRAME_VERIFIED.
    @dependencies LivePersonModelPort, BurstSignalsPort, BurstDecisionPolicy, LivenessSettings
    Class RTM: US-API03-002 | ST-API03-002-BE-05 | no contract
    """

    def __init__(self, model: LivePersonModelPort, signals: BurstSignalsPort, settings: LivenessSettings | None = None,
                 policy: BurstDecisionPolicy | None = None, parallax: Any = None) -> None:
        self._model, self._signals, self._parallax = model, signals, parallax  # R114: `parallax` has `measure(images)` (FaceParallaxService); None leaves rule 8 unmeasured
        self._s = settings or LivenessSettings()
        self._policy = policy or BurstDecisionPolicy(self._s)

    def check(self, data: LivenessInput) -> LivenessVerdict:
        """
        @method BurstLivenessService.check
        @story US-API02-002
        Steps 1 to 5 of the LLD.
        """
        if not self._s.frames_min <= len(data.images) <= self._s.frames_max:
            raise InvalidRequestException([("frames", "count")])
        scores = self._score_frames(data)
        measured = self._with_parallax(self._signals.burst_signals(data.images, **({"flash": data.flash} if data.flash else {})), data)
        decision = self._policy.decide(scores, measured, data.pass_mark, data.allow_challenge)
        detail = {"mean_score": scores.mean, "lowest_score": scores.lowest, "real_share": scores.real_share, "face_change": measured.face_change,
                  "rigidity": measured.rigidity, "flow_speed": measured.flow_speed, "landmark_motion": measured.landmark_motion, "glare": measured.glare, "low_light": float(scores.dim),
                  "parallax": measured.parallax if measured.parallax_measured else -1.0, "flash_response": measured.flash_response if measured.flash_measured else -1.0}
        if decision.code is not None:
            return LivenessVerdict(False, "burst", scores.mean, decision.code, signals={**detail, "rule": float(decision.rule or 0)})
        passed = LivePassCode.LIVE_CHALLENGE_FLOW_VERIFIED if data.challenge_used else LivePassCode.LIVE_MULTI_FRAME_VERIFIED
        return LivenessVerdict(True, "burst", scores.mean, passed.value, signals=detail)

    def _with_parallax(self, measured: BurstSignals, data: LivenessInput) -> BurstSignals:
        """
        @method BurstLivenessService._with_parallax
        @story US-API03-021
        Adds the nose parallax when the service is wired, the setting is on and the face moved enough for the number to mean something; a failing detector leaves it unmeasured.
        """
        if self._parallax is None or not self._s.parallax_enabled:
            return measured
        try:
            reading = self._parallax.measure(data.images)
        except (BaseApiException, ValueError):
            return measured
        if reading is None or reading.motion < self._s.parallax_min_motion:
            return measured
        return replace(measured, parallax=reading.value, parallax_measured=True)

    def _score_frames(self, data: LivenessInput) -> BurstScores:
        """
        @method BurstLivenessService._score_frames
        @story US-API03-002
        Both models score each photo; returns the mean, the lowest and the share labelled real.
        """
        each: list[ModelScore] = [self._model.score(image) for image in data.images]
        values = [m.real_score for m in each]
        return BurstScores(mean=sum(values) / len(values), lowest=min(values), real_share=self._majority(each),
                           dim=sum(1 for m in each if m.low_light) * 2 >= len(each))

    @staticmethod
    def _majority(scores: list[ModelScore]) -> float:
        """
        @method BurstLivenessService._majority
        @story US-API03-002
        The share of photos labelled real.
        """
        return sum(1 for m in scores if m.labelled_real) / len(scores)
