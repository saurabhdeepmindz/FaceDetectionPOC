"""
@file     libs/liveness/services/single_photo_liveness_service.py
@module   Device API: live person
@description
  The single-photo check (tier 1, the weaker fallback): one photo scored by both models.
  In plain words: a real score at or above the setting passes; the reply marks it as the weaker check.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/single_photo_liveness_service.py
@lld-synced v0.1
@status   built
@story    US-API03-004
@subtask  ST-API03-004-BE-01
"""

from config.liveness import LivenessSettings
from libs.common import InvalidRequestException
from libs.liveness.enums.live_pass_code_enum import LivePassCode
from libs.liveness.ports.live_person_check_port import LivenessInput, LivenessVerdict
from libs.ml_runtime import LivePersonModelPort


class SinglePhotoLivenessService:
    """
    @class SinglePhotoLivenessService
    @story US-API03-004
    @subtask ST-API03-004-BE-01
    In plain words: `check(data)` takes exactly one image and returns a tier "single" verdict with `weaker_tier` set.
    @dependencies LivePersonModelPort, LivenessSettings
    Class RTM: US-API03-004 | ST-API03-004-BE-01 | no contract
    """

    def __init__(self, model: LivePersonModelPort, settings: LivenessSettings | None = None) -> None:
        self._model, self._s = model, settings or LivenessSettings()

    def check(self, data: LivenessInput) -> LivenessVerdict:
        """
        @method SinglePhotoLivenessService.check
        @story US-API03-004
        At or above the line (the tenant's saved pass mark, else the platform setting): LIVE_PASSIVE_VERIFIED. Below: SPOOF_DETECTED_PASSIVE_PAD.
        """
        if len(data.images) != 1:
            raise InvalidRequestException([("image", "count")])
        seen = self._model.score(data.images[0])
        score, line = seen.real_score, data.pass_mark if data.pass_mark is not None else self._s.single_pass_min
        s = self._s
        if seen.low_light and s.low_light_enabled:  # R104: a dim face needs a little less, never below the floor and never above the line given
            line = min(line, max(s.low_light_mean_floor, line - s.low_light_mean_relief))
        signals = {"score": score, "low_light": float(seen.low_light)}
        if score >= line:
            return LivenessVerdict(True, "single", score, LivePassCode.LIVE_PASSIVE_VERIFIED.value, weaker_tier=True, signals=signals)
        return LivenessVerdict(False, "single", score, "SPOOF_DETECTED_PASSIVE_PAD", weaker_tier=True, signals=signals)
