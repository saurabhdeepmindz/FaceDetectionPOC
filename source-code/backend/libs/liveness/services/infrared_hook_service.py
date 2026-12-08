"""
@file     libs/liveness/services/infrared_hook_service.py
@module   Device API: live person
@description
  The infrared check (tier 3): contrast, brightness and a live face in the infrared image.
  In plain words: it can only turn a pass into a refusal, never a refusal into a pass.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/infrared_hook_service.py
@lld-synced v0.1
@status   built
@story    US-API03-005
@subtask  ST-API03-005-BE-02
@contract C-API03-01
"""

from config.liveness import LivenessSettings
from libs.liveness.ports.live_person_check_port import LivenessVerdict
from libs.ml_runtime import DecodedImage, InfraredStatsPort

NO_FACE, FLAT = "IR_NO_LIVE_FACE", "IR_FLAT_SURFACE_SPOOF"


class InfraredHookService:
    """
    @class InfraredHookService
    @story US-API03-005
    @subtask ST-API03-005-BE-02
    @contract C-API03-01
    In plain words: `check(image)` gives a refusal code or None; `combine(verdict, image)` turns a pass into a refusal when the infrared image fails.
    @dependencies InfraredStatsPort, LivenessSettings
    Class RTM: US-API03-005 | ST-API03-005-BE-02 | C-API03-01
    """

    def __init__(self, stats: InfraredStatsPort, settings: LivenessSettings | None = None) -> None:
        self._stats = stats
        self._settings = settings or LivenessSettings()

    def check(self, image: DecodedImage) -> str | None:
        """
        @method InfraredHookService.check
        @story US-API03-005
        No live face: IR_NO_LIVE_FACE. Contrast below the limit, or brightness outside the range: IR_FLAT_SURFACE_SPOOF. Otherwise None.
        """
        s, cfg = self._stats.infrared_stats(image), self._settings
        if not s.face_found:
            return NO_FACE
        if s.contrast < cfg.ir_contrast_min or not cfg.ir_brightness_min <= s.brightness <= cfg.ir_brightness_max:
            return FLAT
        return None

    def combine(self, verdict: LivenessVerdict, ir_image: DecodedImage) -> LivenessVerdict:
        """
        @method InfraredHookService.combine
        @story US-API03-005
        A refusal stays a refusal (the image is not even measured). A pass with a failed infrared check becomes a refusal on tier infrared.
        """
        if not verdict.is_live:
            return verdict
        code = self.check(ir_image)
        if code is None:
            return verdict
        return LivenessVerdict(False, "infrared", verdict.score, code, verdict.weaker_tier, verdict.infrared_ignored, verdict.signals)
