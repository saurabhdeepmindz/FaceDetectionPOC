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
        At or above the setting: LIVE_PASSIVE_VERIFIED. Below: SPOOF_DETECTED_PASSIVE_PAD.
        """
        if len(data.images) != 1:
            raise InvalidRequestException([("image", "count")])
        score = self._model.score(data.images[0]).real_score
        if score >= self._s.single_pass_min:
            return LivenessVerdict(True, "single", score, LivePassCode.LIVE_PASSIVE_VERIFIED.value, weaker_tier=True, signals={"score": score})
        return LivenessVerdict(False, "single", score, "SPOOF_DETECTED_PASSIVE_PAD", weaker_tier=True, signals={"score": score})
