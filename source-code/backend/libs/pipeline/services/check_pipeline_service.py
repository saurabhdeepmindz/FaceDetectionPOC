"""
@file     libs/pipeline/services/check_pipeline_service.py
@module   Device API: checks
@description
  The check pipeline of the device calls: consume the challenge, read the tenant policy, run the capture stage, embed, compare, record the call,
  and list the checks that were switched off.
  In plain words: one call does a whole verify; every reply says which checks were not run.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/libs/pipeline/services/check_pipeline_service.py
@lld-synced v0.1
@status   built
@story    US-API02-002
@subtask  ST-API02-002-BE-01
@contract C-API02-01
@owasp    A04 AC-SEC-API-02-19
@owasp    A09 AC-SEC-API-02-17
"""
import time
from typing import Any, Protocol

from libs.common import BaseApiException, RejectionReplyPolicy, TenantScope
from libs.ml_runtime import FaceEmbedderPort
from libs.pipeline.errors.photo_rejected_exception import PhotoRejectedException
from libs.pipeline.ports.live_person_port import LivePersonPort
from libs.pipeline.ports.policy_reader_port import PolicyReaderPort, TenantCheckPolicy
from libs.pipeline.services.call_record_service import CallRecordService
from libs.pipeline.services.capture_stage_service import CaptureStageService
from libs.recognition import VerifyService

CHALLENGE_CODE = "INVALID_OR_REPLAYED_CHALLENGE"
QUALITY_NAMES = ("face_height_pct", "face_center_offset_pct", "yaw", "pitch", "roll", "faces_found", "background_faces_ignored")


class VerifyInput(Protocol):
    """What the pipeline reads from the checked verify request."""

    tenant_id: str
    key_id: str
    external_user_id: str
    group_id: str
    photos: tuple[str, ...]
    ir_image: str | None
    challenge_id: str | None
    threshold: float | None


class CheckPipelineService:
    """
    @class CheckPipelineService
    @story US-API02-002
    @subtask ST-API02-002-BE-01
    @contract C-API02-01
    @owasp A04 AC-SEC-API-02-19
    @owasp A09 AC-SEC-API-02-17
    In plain words: `verify(command)` returns the result dict the presenter reads, or raises the refusal. One log row is written for every
    call. A challenge works once and before anything else runs.
    @dependencies LivePersonPort, PolicyReaderPort, CaptureStageService, FaceEmbedderPort, VerifyService, CallRecordService
    Class RTM: US-API02-002 | ST-API02-002-BE-01 | C-API02-01 | A04 AC-SEC-API-02-19; A09 AC-SEC-API-02-17
    """

    def __init__(self, live: LivePersonPort, policies: PolicyReaderPort, capture: CaptureStageService, embedder: FaceEmbedderPort,
                 verifier: VerifyService, records: CallRecordService, request_id: Any = None, identifier: Any = None) -> None:
        self._live, self._policies, self._capture, self._embedder = live, policies, capture, embedder
        self._verifier, self._records, self._request_id = verifier, records, request_id or (lambda: "")
        self._identifier = identifier

    async def verify(self, command: VerifyInput) -> dict:
        """
        @method CheckPipelineService.verify
        @story US-API02-002
        """
        return await self._call(command, "verify", self._verify_work)

    async def identify(self, command: Any) -> dict:
        """
        @method CheckPipelineService.identify
        @story US-API02-003
        The same flow as verify with the search of a group instead of one employee.
        """
        return await self._call(command, "identify", self._identify_work)

    async def _call(self, command: Any, call: str, work: Any) -> dict:
        started, timings, policy = time.perf_counter(), {}, None
        try:
            self.consume_challenge(command.tenant_id, command.challenge_id)
            policy = self._policies.read(command.tenant_id)
            seen, embedding = self._capture_and_embed(command, policy, timings)
            result = await work(command, TenantScope.for_tenant(command.tenant_id, command.key_id), embedding.vector, policy, seen)
        except BaseApiException as refusal:
            timings["total"] = round((time.perf_counter() - started) * 1000, 1)
            await self._write(command, "refused" if isinstance(refusal, PhotoRejectedException) else "failed", refusal.code, timings, policy, call)
            raise self._standard_reply(refusal) from refusal
        timings["total"] = round((time.perf_counter() - started) * 1000, 1)
        result.update(self._common(seen, policy, timings))
        await self._write(command, "matched" if result["matched"] else "not_matched", None, timings, policy, call, result["gate"], result)
        return result

    @staticmethod
    def _standard_reply(refusal: BaseApiException) -> BaseApiException:
        """A photo refusal with a known code gets the standard message and hint of the list; other refusals pass unchanged."""
        policy = RejectionReplyPolicy()
        if isinstance(refusal, PhotoRejectedException) and policy.known(refusal.code):
            reply = policy.reply_for(refusal.code)
            return PhotoRejectedException(reply.code, reply.message, reply.hint)
        return refusal

    def _capture_and_embed(self, command: Any, policy: TenantCheckPolicy, timings: dict) -> tuple[Any, Any]:
        step = time.perf_counter()
        seen = self._capture.run(command.tenant_id, list(command.photos), command.ir_image, None, policy.liveness_check_on, policy.presence_check_on)
        timings["capture"] = round((time.perf_counter() - step) * 1000, 1)
        return seen, self._embedder.embed(seen.best_image)

    def _common(self, seen: Any, policy: TenantCheckPolicy, timings: dict) -> dict:
        live = {"is_live": seen.live.is_live, "tier": seen.live.tier, "score": seen.live.score, "reason": None}
        return {"liveness": live, "gate": {name: seen.figures.get(name, 0) for name in QUALITY_NAMES},
                "checks_not_run": self.skipped_checks(policy), "timings_ms": dict(timings),
                "background_faces_ignored": int(seen.figures.get("background_faces_ignored", 0))}

    async def _verify_work(self, command: Any, scope: TenantScope, vector: tuple, policy: TenantCheckPolicy, seen: Any) -> dict:
        found = await self._verifier.verify(scope, command.group_id, command.external_user_id, vector, policy.threshold, policy.min_threshold, command.threshold)
        return {"matched": found.matched, "external_user_id": command.external_user_id, "group_id": command.group_id, "similarity": found.similarity,
                "threshold_used": found.threshold_used, "request_threshold_used": found.request_threshold_used,
                "request_threshold_changed": found.request_threshold_changed}

    async def _identify_work(self, command: Any, scope: TenantScope, vector: tuple, policy: TenantCheckPolicy, seen: Any) -> dict:
        found = await self._identifier.identify(scope, command.group_id, vector, command.top_k, policy.threshold, policy.min_threshold, command.threshold)
        return {"matched": found.matched, "candidates": found.candidates, "threshold_used": found.threshold_used,
                "request_threshold_used": found.request_threshold_used, "request_threshold_changed": found.request_threshold_changed}

    def consume_challenge(self, tenant_id: str, challenge_id: str | None) -> None:
        """
        @method CheckPipelineService.consume_challenge
        @story US-API02-013
        @owasp A04 AC-SEC-API-02-19
        A challenge is used once, for its own tenant; an unknown, expired, used or foreign one is refused and nothing else runs.
        """
        if challenge_id is not None and not self._live.consume_challenge(tenant_id, challenge_id):
            raise PhotoRejectedException(CHALLENGE_CODE, "The challenge is unknown, expired or already used.", "Start again.")

    @staticmethod
    def skipped_checks(policy: TenantCheckPolicy) -> list[str]:
        """
        @method CheckPipelineService.skipped_checks
        @story US-API02-002
        @owasp A09 AC-SEC-API-02-17
        The names of the checks the tenant switched off, so the reply and the log row say "not run" for each.
        """
        return [name for name, on in (("presence", policy.presence_check_on), ("liveness", policy.liveness_check_on)) if not on]

    async def _write(self, command: Any, outcome: str, code: str | None, timings: dict, policy: TenantCheckPolicy | None, call: str,
                     figures: dict | None = None, result: dict | None = None) -> None:
        extra = {"gate_figures": {**(figures or {}), "checks_not_run": self.skipped_checks(policy) if policy else []},
                 "strictness_used": None if result is None else str(result["threshold_used"]), "photos_count": len(command.photos)}
        await self._records.record(command.tenant_id, command.key_id, command.group_id, outcome, self._request_id(), timings, code,
                                   call=call, **extra)
