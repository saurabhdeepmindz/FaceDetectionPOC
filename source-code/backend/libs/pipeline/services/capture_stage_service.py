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
from dataclasses import dataclass, replace
from typing import Any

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
    images: tuple[DecodedImage, ...] = ()  # R106: every decoded photo of the call, in memory only, for the head-turn check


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

    def __init__(self, decoder: ImageDecoderPort, gate: PresenceGatePort, live: LivePersonPort, profile: GateProfilePolicy | None = None,
                 profile_for: Any = None, pass_mark_for: Any = None, group_overrides_for: Any = None) -> None:
        self._decoder, self._gate, self._live_port = decoder, gate, live
        self._profile = profile or GateProfilePolicy()
        self._profile_for = profile_for  # tenant_id -> GateProfile | None (the saved values of the tenant)
        self._group_overrides_for = group_overrides_for  # (tenant_id, group_id) -> {GateProfile field: value} set by the group (R125)
        self._pass_mark_for = pass_mark_for  # tenant_id -> float | None (the saved live-person pass mark)

    def run(self, tenant_id: str, photos: list[str], ir_image: str | None, challenge_id: str | None, require_liveness: bool,
            presence_on: bool = True, allow_challenge: bool = False, flash_key: str | None = None, group_id: str | None = None) -> CaptureResult:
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
        verdict = self._gate.assess(images, self._tenant_profile(tenant_id, group_id)) if presence_on else GateVerdict(True, 0, figures={})
        if not verdict.passed:
            raise PhotoRejectedException(verdict.code or "INVALID_IMAGE", verdict.message or "The photo is not good enough.", verdict.hint)
        best = verdict.best()
        if not 0 <= best < len(images):  # a gate that names a photo that does not exist is not trusted
            raise PhotoRejectedException("INVALID_IMAGE", "The photo could not be used.", "Retake.")
        live = self._live(images, ir, tier, self._pass_mark_for(tenant_id) if self._pass_mark_for is not None else None, allow_challenge, flash_key) if require_liveness else LiveVerdict(is_live=True, tier="none")
        return CaptureResult(best_image=images[best], best_index=best, figures=dict(verdict.figures), live=live, images=tuple(images))

    def inspect(self, tenant_id: str, data: bytes, group_id: str | None = None) -> GateVerdict:
        """
        @method CaptureStageService.inspect
        @story US-API04-005
        Judges one frame with the same decoder, gate and profile (saved values, then the group's own limits) as a check, and returns the verdict without raising for a refusal.
        Nothing is logged, counted or kept; a picture that cannot be read raises INVALID_IMAGE.
        """
        return self._gate.assess([self._decoder.decode(data)], self._tenant_profile(tenant_id, group_id))

    def _tenant_profile(self, tenant_id: str, group_id: str | None = None) -> Any:
        """The tenant's saved profile when the reader gives one, otherwise the platform enrolment profile; then the limits the call's group set for itself (R125)."""
        saved = self._profile_for(tenant_id) if self._profile_for is not None else None
        base = saved or self._profile.enrol_profile()
        mine = self._group_overrides_for(tenant_id, group_id) if self._group_overrides_for is not None and group_id else None
        return replace(base, **mine) if mine else base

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

    def _live(self, images: list[DecodedImage], ir: DecodedImage | None, tier: Tier, pass_mark: float | None = None, allow_challenge: bool = False,
              flash_key: str | None = None) -> LiveVerdict:
        """
        @method CaptureStageService._live
        @story US-API01-002
        Runs the check for the visible photos; a failed infrared check overrides a pass. A spoof raises and stops.
        """
        extra: dict[str, Any] = {} if pass_mark is None else {"pass_mark": pass_mark}  # the saved pass mark goes only when there is one
        if allow_challenge and len(images) > 1:
            extra["allow_challenge"] = True  # R106: only a burst can be asked to turn the head
        if flash_key and len(images) > 1:
            extra["flash_key"] = flash_key  # R114: the challenge id says whether flash colours were asked for and which
        first = verdict = self._live_port.check(images, "burst" if len(images) > 1 else "single", **extra)
        if ir is not None and verdict.is_live:
            verdict = self._live_port.check([ir], "infrared")
        if not verdict.is_live:
            raise PhotoRejectedException(verdict.code or "LIVENESS_FAILED", verdict.message or "A live face could not be confirmed.", "Live face please.")
        return LiveVerdict(is_live=True, tier=tier if verdict.tier != "none" else "none", score=verdict.score if first.score is None else first.score,
                           pass_code=first.pass_code, weaker_tier=first.weaker_tier, signals=first.signals)
