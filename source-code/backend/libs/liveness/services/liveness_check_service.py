"""
@file     libs/liveness/services/liveness_check_service.py
@module   Device API: live person
@description
  Chooses the tier of the live-person check from the input and the tenant's infrared switch, and runs it.
  In plain words: burst for 2 to 5 photos, single for one; an infrared image counts only when the tenant switch is on, otherwise it is ignored and the reply says so.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/liveness/services/liveness_check_service.py
@lld-synced v0.1
@status   built
@story    US-API03-005
@subtask  ST-API03-005-BE-05
"""

from typing import Any, Protocol

from libs.common import ServiceUnavailableException
from libs.liveness.ports.live_person_check_port import LivenessInput, LivenessVerdict


class InfraredHook(Protocol):
    """Applies the infrared check to a verdict: a failed infrared check turns a pass into a refusal, never the other way."""

    def combine(self, verdict: LivenessVerdict, ir_image: Any) -> LivenessVerdict: ...


class LivenessCheckService:
    """
    @class LivenessCheckService
    @story US-API03-005
    @subtask ST-API03-005-BE-05
    In plain words: `check(data)` runs the burst or single-photo service for the tier; the tenant's infrared switch comes in the input.
    With the switch on and an infrared image but no hook installed, the call fails closed (503).
    @dependencies BurstLivenessService, SinglePhotoLivenessService, InfraredHook
    Class RTM: US-API03-005 | ST-API03-005-BE-05 | no contract
    """

    def __init__(self, burst: Any, single: Any, infrared: InfraredHook | None = None) -> None:
        self._burst, self._single, self._infrared = burst, single, infrared

    def check(self, data: LivenessInput) -> LivenessVerdict:
        """
        @method LivenessCheckService.check
        @story US-API03-005
        """
        tier, use_ir, ignored = self._choose_tier(data)
        verdict = (self._burst if tier == "burst" else self._single).check(data)
        if use_ir:
            if self._infrared is None:
                raise ServiceUnavailableException()
            verdict = self._infrared.combine(verdict, data.ir_image)
        return verdict if not ignored else LivenessVerdict(verdict.is_live, verdict.tier, verdict.score, verdict.code, verdict.weaker_tier, True, verdict.signals)

    @staticmethod
    def _choose_tier(data: LivenessInput) -> tuple[str, bool, bool]:
        """
        @method LivenessCheckService._choose_tier
        @story US-API03-005
        Returns the visible-light tier, whether the infrared check applies, and whether an infrared image was ignored (switch off).
        """
        tier = "burst" if len(data.images) > 1 else "single"
        has_ir = data.ir_image is not None
        return tier, has_ir and data.infrared_on, has_ir and not data.infrared_on
