"""
@file     libs/pipeline/services/live_person_stage_service.py
@module   Device API: live person
@description
  Makes the liveness library satisfy the LivePersonPort of the capture stage.
  In plain words: enrol, verify, identify and the standalone call use the same live-person code; a challenge that cannot be checked refuses the call.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/pipeline/services/live_person_stage_service.py
@lld-synced v0.1
@status   built
@story    US-API03-002
@subtask  ST-API03-002-BE-07
@contract C-API03-01
"""

from dataclasses import replace
from typing import Any

from libs.common import ForbiddenException, RejectionReplyPolicy, ServiceUnavailableException
from libs.liveness import LivenessInput, WeakerTierPolicy, flash_sequence_for
from libs.ml_runtime import DecodedImage
from libs.pipeline.ports.live_person_port import LiveVerdict, Tier

STORE_DOWN = (OSError, TimeoutError, RuntimeError)


class LivePersonStageService:
    """
    @class LivePersonStageService
    @story US-API03-002
    @subtask ST-API03-002-BE-07
    @contract C-API03-01
    @owasp A04 AC-SEC-API-03-15
    In plain words: `consume_challenge` and `check` of `LivePersonPort`. A store that fails refuses the call (503); a single photo needs the tenant's permission.
    @dependencies LivenessCheckService, ChallengeService, InfraredHookService, WeakerTierPolicy, RejectionReplyPolicy
    Class RTM: US-API03-002 | ST-API03-002-BE-07 | C-API03-01 | A04 AC-SEC-API-03-15
    """

    def __init__(self, checker: Any, challenges: Any, infrared: Any, weaker_allowed: bool = True, policy: WeakerTierPolicy | None = None) -> None:
        self._checker, self._challenges, self._infrared = checker, challenges, infrared
        self._weaker_allowed, self._policy = weaker_allowed, policy or WeakerTierPolicy()

    def consume_challenge(self, tenant_id: str, challenge_id: str) -> bool:
        """
        @method LivePersonStageService.consume_challenge
        @story US-API03-002
        True once for a fresh challenge of this tenant. A store that fails: the challenge cannot be checked, so the call is refused (503), never let through.
        """
        try:
            return bool(self._challenges.accepts(tenant_id, challenge_id))
        except STORE_DOWN:
            if not self._policy.allow("burst", True, False, self._weaker_allowed):
                raise ServiceUnavailableException() from None
            return False  # only reached if a changed policy allowed it; a challenge that could not be checked is still not accepted

    def check(self, images: list[DecodedImage], tier: Tier, pass_mark: float | None = None, allow_challenge: bool = False, flash_key: str | None = None) -> LiveVerdict:
        """
        @method LivePersonStageService.check
        @story US-API03-002
        The infrared tier measures the one infrared image; the others run the liveness service. A refusal carries the code and its fixed text.
        """
        if tier == "infrared":
            code = self._infrared.check(images[0])
            return self._verdict(code is None, "infrared", None, code)
        if not self._policy.allow(tier, False, True, self._weaker_allowed):
            raise ForbiddenException("single photo is not allowed for this tenant")
        seen = self._checker.check(LivenessInput(list(images), pass_mark=pass_mark, allow_challenge=allow_challenge, flash=flash_sequence_for(flash_key)))
        out = self._verdict(seen.is_live, seen.tier, seen.score, None if seen.is_live else seen.code)
        return replace(out, pass_code=seen.code if seen.is_live else None, weaker_tier=seen.weaker_tier, signals=dict(seen.signals))

    @staticmethod
    def _verdict(is_live: bool, tier: str, score: float | None, code: str | None) -> LiveVerdict:
        message = None if is_live or code is None else RejectionReplyPolicy().reply_for(code).message
        return LiveVerdict(is_live=is_live, tier=tier, score=score, code=code, message=message)  # type: ignore[arg-type]
