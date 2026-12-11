"""
@file     libs/pipeline/services/liveness_only_pipeline_service.py
@module   Device API: live person
@description
  The standalone live-person pipeline: decode, gate and live-person check through the shared capture stage; no embedding, nothing stored.
  In plain words: asks only whether a real person is in front of the camera.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/pipeline/services/liveness_only_pipeline_service.py
@lld-synced v0.1
@status   built
@story    US-API03-001
@subtask  ST-API03-001-BE-10
"""

from typing import Any

from libs.common import BaseApiException, ForbiddenException, ServiceUnavailableException
from libs.pipeline.ports.policy_reader_port import PolicyReaderPort, prepare_policy
from libs.pipeline.services.call_record_service import CallRecordService
from libs.pipeline.services.capture_stage_service import CaptureStageService


class LivenessOnlyPipelineService:
    """
    @class LivenessOnlyPipelineService
    @story US-API03-001
    @subtask ST-API03-001-BE-10
    In plain words: `run(...)` calls the shared `CaptureStageService` with the live-person check always on, and returns the live verdict
    and the gate figures. It has no embedder and no store, so no template can be made here. (The full class of ST-API03-001-BE-06
    grows from this wiring in R17.)
    @dependencies CaptureStageService
    Class RTM: US-API03-001 | ST-API03-001-BE-10 | no contract
    """

    def __init__(self, capture: CaptureStageService, policies: PolicyReaderPort | None = None, records: CallRecordService | None = None,
                 spoof: Any = None) -> None:
        self._capture, self._policies, self._records, self._spoof = capture, policies, records, spoof

    def run(self, tenant_id: str, photos: list[str], ir_image: str | None, challenge_id: str | None) -> dict:
        """
        @method LivenessOnlyPipelineService.run
        @story US-API03-001
        The tenant switch is read first: off means FORBIDDEN and nothing runs. A spoof or a gate failure raises `PhotoRejectedException` with its code.
        """
        if self._policies is not None and not self._policies.read(tenant_id).standalone_liveness_on:
            raise ForbiddenException("standalone check is off for this tenant")  # stand-in without a reader: on
        flash = {"flash_key": challenge_id} if challenge_id else {}  # R117: a flash challenge id makes the burst check read the flash colours
        seen = self._capture.run(tenant_id, photos, ir_image, challenge_id, True, **flash)
        live = seen.live
        return {"is_live": live.is_live, "tier": live.tier, "score": live.score, "reason": None, "gate": dict(seen.figures), "pass_code": live.pass_code,
                "weaker_tier": live.weaker_tier, "signals": dict(live.signals or {})}

    async def run_recorded(self, tenant_id: str, key_prefix: str, request_id: str, photos: list[str], ir_image: str | None,
                           challenge_id: str | None) -> dict:
        """
        @method LivenessOnlyPipelineService.run_recorded
        @story US-API03-008
        @owasp A09 AC-SEC-API-03-10
        `run`, then one log row (outcome, tier, reason code; no image). A refusal is logged and raised again unchanged. No log installed: 503.
        """
        if self._records is None:
            raise ServiceUnavailableException()
        try:
            await prepare_policy(self._policies, tenant_id)
            seen = self.run(tenant_id, photos, ir_image, challenge_id)
        except BaseApiException as refusal:
            code = getattr(refusal, "code", None)
            await self._records.record(tenant_id, key_prefix, "", "refused", request_id, {}, code, call="liveness", photos_count=len(photos))
            if self._spoof is not None and self._spoof.is_spoof(code):
                self._spoof.record_refusal(tenant_id, key_prefix)
            raise
        await self._records.record(tenant_id, key_prefix, "", "live" if seen["is_live"] else "not_live", request_id, {}, None, call="liveness",
                                   photos_count=len(photos), gate_figures=seen["gate"])
        return seen
