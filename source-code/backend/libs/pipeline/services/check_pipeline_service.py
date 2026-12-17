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
import asyncio
import time
from dataclasses import dataclass
from typing import Any, Protocol

from libs.common import BaseApiException, InvalidRequestException, RejectionReplyPolicy, ServiceUnavailableException, TenantScope
from libs.ml_runtime import FaceEmbedderPort
from libs.pipeline.errors.head_turn_required_exception import HeadTurnRequiredException
from libs.pipeline.errors.photo_rejected_exception import PhotoRejectedException
from libs.pipeline.ports.live_person_port import LivePersonPort
from libs.pipeline.ports.policy_reader_port import PolicyReaderPort, TenantCheckPolicy, prepare_policy
from libs.pipeline.services.call_record_service import CallRecordService
from libs.pipeline.services.capture_stage_service import CaptureStageService
from libs.recognition import VerifyService

CHALLENGE_CODE = "INVALID_OR_REPLAYED_CHALLENGE"
HEAD_TURN_REQUIRED = "HEAD_TURN_CHALLENGE_REQUIRED"
HEAD_TURN_FAILED = "HEAD_TURN_CHALLENGE_FAILED"
HEAD_TURN_PASS = "LIVE_3D_HEAD_TURN_VERIFIED"
STORE_DOWN = (OSError, TimeoutError, RuntimeError)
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


@dataclass(frozen=True)
class ResumedCommand:
    """The command of a check that was answered with a head-turn challenge: the old call's facts from the challenge, the new photos from the caller."""

    tenant_id: str
    key_id: str
    group_id: str
    photos: tuple[str, ...]
    external_user_id: str | None = None
    top_k: int | None = None
    threshold: float | None = None
    ir_image: str | None = None
    challenge_id: str | None = None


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
                 verifier: VerifyService, records: CallRecordService, request_id: Any = None, identifier: Any = None,
                 turns: Any = None, turn_check: Any = None) -> None:
        self._live, self._policies, self._capture, self._embedder = live, policies, capture, embedder
        self._verifier, self._records, self._request_id = verifier, records, request_id or (lambda: "")
        self._identifier = identifier
        self._turns, self._turn_check = turns, turn_check  # R106: a HeadTurnChallengeService and a HeadTurnCheckService, or None for no head-turn challenge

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

    async def complete(self, tenant_id: str, key_id: str, token: str, photos: tuple[str, ...]) -> dict:
        """
        @method CheckPipelineService.complete
        @story US-API03-018
        @owasp A01 AC-SEC-API-03-20
        Finishes a check that was answered with HEAD_TURN_CHALLENGE_REQUIRED. The token works once, for its own tenant; the whole check then runs again on the
        new photos (gate, live-person rules without the challenge, head turn, template, match), so the person is judged by the new photos only. Returns
        `{"call", "group_id", "result"}`.
        """
        if self._turns is None or self._turn_check is None:
            raise ServiceUnavailableException()
        try:
            record = self._turns.consume(tenant_id, token)
        except STORE_DOWN:
            raise ServiceUnavailableException() from None
        if record is None:
            raise PhotoRejectedException(CHALLENGE_CODE, "The challenge is unknown, expired or already used.", "Start again.")
        command = ResumedCommand(tenant_id, key_id, record.group_id, photos, record.external_user_id, record.top_k, record.threshold)
        work = self._verify_work if record.call == "verify" else self._identify_work
        result = await self._call(command, record.call, work, turn=record)
        return {"call": record.call, "group_id": record.group_id, "result": result}

    async def _call(self, command: Any, call: str, work: Any, turn: Any = None) -> dict:
        started, timings, policy = time.perf_counter(), {}, None
        try:
            self.consume_challenge(command.tenant_id, command.challenge_id)
            await prepare_policy(self._policies, command.tenant_id)
            policy = self._policies.read(command.tenant_id)
            seen, embedding = await asyncio.to_thread(self._capture_and_embed, command, policy, timings, turn)
            match_started = time.perf_counter()
            result = await work(command, TenantScope.for_tenant(command.tenant_id, command.key_id), embedding.vector, policy, seen)
            timings["match"] = round((time.perf_counter() - match_started) * 1000, 1)
        except BaseApiException as refusal:
            timings["total"] = round((time.perf_counter() - started) * 1000, 1)
            refusal = self._head_turn_reply(refusal, command, call, turn)
            await self._write(command, "refused" if isinstance(refusal, PhotoRejectedException) else "failed", refusal.code, timings, policy, call)
            raise self._standard_reply(refusal) from refusal
        timings["total"] = round((time.perf_counter() - started) * 1000, 1)
        result.update(self._common(seen, policy, timings))
        if turn is not None:
            result["liveness"]["reason"] = HEAD_TURN_PASS  # R106: the person passed through the head-turn challenge
        await self._write(command, "matched" if result["matched"] else "not_matched", None, timings, policy, call, result["gate"], result)
        return result

    @staticmethod
    def _standard_reply(refusal: BaseApiException) -> BaseApiException:
        """A photo refusal with a known code gets the standard message and hint of the list; other refusals pass unchanged."""
        policy = RejectionReplyPolicy()
        if isinstance(refusal, HeadTurnRequiredException):
            return refusal
        if isinstance(refusal, PhotoRejectedException) and policy.known(refusal.code):
            reply = policy.reply_for(refusal.code)
            return PhotoRejectedException(reply.code, reply.message, reply.hint)
        return refusal

    def _head_turn_reply(self, refusal: BaseApiException, command: Any, call: str, turn: Any) -> BaseApiException:
        """
        @method CheckPipelineService._head_turn_reply
        @story US-API03-018
        A borderline live-person refusal of a first call becomes the head-turn challenge (a token is issued for this tenant and call). A call that was
        already resumed never gets a second challenge; a store that fails refuses the call (503).
        """
        if turn is not None or self._turns is None or not isinstance(refusal, PhotoRejectedException) or refusal.code != HEAD_TURN_REQUIRED:
            return refusal
        try:
            issued = self._turns.issue(command.tenant_id, call, command.group_id, getattr(command, "external_user_id", None),
                                       getattr(command, "top_k", None), command.threshold)
        except STORE_DOWN:
            return ServiceUnavailableException()
        return HeadTurnRequiredException(issued.token, issued.direction, issued.required_yaw_change, issued.expires_in_seconds, issued.instruction)

    def _capture_and_embed(self, command: Any, policy: TenantCheckPolicy, timings: dict, turn: Any = None) -> tuple[Any, Any]:
        if turn is None and len(command.photos) < policy.check_photos:  # R124: the platform setting 'photos per check'; a resumed head turn sends its own burst
            raise InvalidRequestException([("frames", "too_few")])
        step = time.perf_counter()
        ask = self._turns is not None and turn is None and getattr(command, "allow_challenge", True)  # R106: a first call may be answered with a head-turn challenge; a resumed one may not
        flash = {"flash_key": command.challenge_id} if getattr(command, "challenge_id", None) else {}  # R114: the (already used) challenge id tells which flash colours were shown
        seen = self._capture.run(command.tenant_id, list(command.photos), command.ir_image, None, policy.liveness_check_on, policy.presence_check_on, ask, group_id=getattr(command, "group_id", None), **flash)
        timings["capture"] = round((time.perf_counter() - step) * 1000, 1)
        if turn is not None:
            self._check_turn(seen, turn, policy)
        embed_started = time.perf_counter()
        embedding = self._embedder.embed(seen.best_image)
        timings["embed"] = round((time.perf_counter() - embed_started) * 1000, 1)
        return seen, embedding

    def _check_turn(self, seen: Any, turn: Any, policy: TenantCheckPolicy) -> None:
        """
        @method CheckPipelineService._check_turn
        @story US-API03-018
        The head must have turned in the asked direction and be one person. A tenant that switched the live-person check off cannot reach this (no challenge
        is issued for it); if it does, the head turn is still judged.
        """
        verdict = self._turn_check.check(list(seen.images), turn.direction)
        if not verdict.ok:
            raise PhotoRejectedException(HEAD_TURN_FAILED, "A live face could not be confirmed.", "Show a live face.")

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
        return {"matched": found.matched, "candidates": found.candidates, "ambiguous_match": bool(getattr(found, "ambiguous", False)), "threshold_used": found.threshold_used,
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

    @staticmethod
    def _person_of(result: dict | None) -> dict:
        """
        @method CheckPipelineService._person_of
        @story US-TEN01-020
        R127: who the call matched and how well, for the tenant's own audit trail. A verify keeps the outside ID it asked about and its similarity; an identify keeps the best
        candidate's score, and that candidate's outside ID only when the call matched. No name, no template, no image.
        """
        if result is None:
            return {}
        if "similarity" in result:
            return {"external_user_id": result.get("external_user_id"), "match_score": result["similarity"]}
        best = (result.get("candidates") or [None])[0]
        if best is None:
            return {}
        return {"external_user_id": best["external_user_id"] if result.get("matched") else None, "match_score": best["similarity"]}

    async def _write(self, command: Any, outcome: str, code: str | None, timings: dict, policy: TenantCheckPolicy | None, call: str,
                     figures: dict | None = None, result: dict | None = None) -> None:
        extra = {"gate_figures": {**(figures or {}), "checks_not_run": self.skipped_checks(policy) if policy else []},
                 "strictness_used": None if result is None else str(result["threshold_used"]), "photos_count": len(command.photos), **self._person_of(result)}
        await self._records.record(command.tenant_id, command.key_id, command.group_id, outcome, self._request_id(), timings, code,
                                   call=call, **extra)
