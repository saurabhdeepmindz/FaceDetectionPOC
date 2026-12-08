"""
@file     libs/pipeline/services/capture_stage_service.py
@module   Device API: capture stage
@description
  The capture stage shared by the device calls: consume the challenge, decode the photos in memory, run the quality gate, pick the best photo, run the live-person check.
  In plain words: one place decides if a set of photos is good and live enough; nothing is stored.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/services/capture_stage_service.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-11
@contract C-API01-01
"""

import base64
import binascii
from dataclasses import dataclass

from libs.ml_runtime import DecodedImage, ImageDecoderPort, InvalidImageException
from libs.pipeline.errors.photo_rejected_exception import PhotoRejectedException
from libs.pipeline.policies.gate_profile_policy import GateProfilePolicy
from libs.pipeline.ports.live_person_port import LivePersonPort, LiveVerdict, Tier
from libs.pipeline.ports.presence_gate_port import GateVerdict, PresenceGatePort

CHALLENGE_CODE = "INVALID_OR_REPLAYED_CHALLENGE"


@dataclass(frozen=True)
class CaptureResult:
    """The best photo (in memory only), the gate figures and the live verdict."""

    best_image: DecodedImage
    best_index: int
    figures: dict
    live: LiveVerdict


class CaptureStageService:
    """
    @class CaptureStageService
    @story US-API01-002
    @subtask ST-API01-002-BE-11
    @contract C-API01-01
    In plain words: `run(tenant_id, photos, ir_image, challenge_id, require_liveness)` returns a `CaptureResult` or raises
    `InvalidImageException` or `PhotoRejectedException`.
    @dependencies ImageDecoderPort, PresenceGatePort, LivePersonPort, GateProfilePolicy
    Class RTM: US-API01-002 | ST-API01-002-BE-11 | C-API01-01
    """

    def __init__(self, decoder: ImageDecoderPort, gate: PresenceGatePort, live: LivePersonPort, profile: GateProfilePolicy | None = None) -> None:
        self._decoder, self._gate, self._live_port = decoder, gate, live
        self._profile = profile or GateProfilePolicy()

    def run(self, tenant_id: str, photos: list[str], ir_image: str | None, challenge_id: str | None, require_liveness: bool,
            presence_on: bool = True) -> CaptureResult:
        """
        @method CaptureStageService.run
        @story US-API01-002
        Steps in the order of the LLD: challenge, decode, tier, gate, best photo, live check, result.
        """
        if challenge_id is not None and not self._live_port.consume_challenge(tenant_id, challenge_id):
            raise PhotoRejectedException(CHALLENGE_CODE, "The challenge is unknown, expired or already used.", "Start again.")
        images = [self._decode(text) for text in photos]
        ir = self._decode(ir_image) if ir_image else None
        tier = self._pick_tier(len(images), ir is not None)
        verdict = self._gate.assess(images, self._profile.enrol_profile()) if presence_on else GateVerdict(True, 0, figures={})
        if not verdict.passed:
            raise PhotoRejectedException(verdict.code or "INVALID_IMAGE", verdict.message or "The photo is not good enough.", verdict.hint)
        best = verdict.best()
        if not 0 <= best < len(images):  # a gate that names a photo that does not exist is not trusted
            raise PhotoRejectedException("INVALID_IMAGE", "The photo could not be used.", "Retake.")
        live = self._live(images, ir, tier) if require_liveness else LiveVerdict(is_live=True, tier="none")
        return CaptureResult(best_image=images[best], best_index=best, figures=dict(verdict.figures), live=live)

    @staticmethod
    def _pick_tier(count: int, has_ir: bool) -> Tier:
        """
        @method CaptureStageService._pick_tier
        @story US-API01-002
        burst for 2 or more photos, single for one; an infrared image on top is the infrared tier.
        """
        if has_ir:
            return "infrared"
        return "burst" if count > 1 else "single"

    def _decode(self, text: str) -> DecodedImage:
        try:
            data = base64.b64decode(text, validate=True)
        except (binascii.Error, ValueError):
            raise InvalidImageException() from None
        return self._decoder.decode(data)

    def _live(self, images: list[DecodedImage], ir: DecodedImage | None, tier: Tier) -> LiveVerdict:
        """
        @method CaptureStageService._live
        @story US-API01-002
        Runs the check for the visible photos; a failed infrared check overrides a pass. A spoof raises and stops.
        """
        first = verdict = self._live_port.check(images, "burst" if len(images) > 1 else "single")
        if ir is not None and verdict.is_live:
            verdict = self._live_port.check([ir], "infrared")
        if not verdict.is_live:
            raise PhotoRejectedException(verdict.code or "LIVENESS_FAILED", verdict.message or "A live face could not be confirmed.", "Live face please.")
        return LiveVerdict(is_live=True, tier=tier if verdict.tier != "none" else "none", score=verdict.score if first.score is None else first.score,
                           pass_code=first.pass_code, weaker_tier=first.weaker_tier, signals=first.signals)
