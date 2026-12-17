"""
@file     libs/pipeline/services/enrollment_pipeline_service.py
@module   Device API: enrolment
@description
  The enrolment pipeline: read the requirement, run the capture stage, embed the best photo, store, and record the call (also on a refusal).
  In plain words: one call does the whole enrolment; the route only passes the checked request in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/services/enrollment_pipeline_service.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-10
@contract C-API01-01
"""

import asyncio
import time
from typing import Any, Protocol

from libs.common import BaseApiException, SandboxKeyPolicy
from libs.employees import EnrollmentPort, StoreCommand
from libs.ml_runtime import FaceEmbedderPort
from libs.pipeline.errors.photo_rejected_exception import PhotoRejectedException
from libs.pipeline.policies.enrol_requirement_policy import EnrolRequirementPolicy
from libs.pipeline.services.call_record_service import CallRecordService
from libs.pipeline.services.capture_stage_service import CaptureStageService

QUALITY_NAMES = ("face_height_pct", "face_center_offset_pct", "yaw", "pitch", "roll", "faces_found", "background_faces_ignored")


class EnrollInput(Protocol):
    """What the pipeline reads from the checked request (the command of the app layer satisfies it)."""

    tenant_id: str
    key_id: str
    external_user_id: str
    full_name: str
    group_id: str
    photos: tuple[str, ...]
    ir_image: str | None
    challenge_id: str | None
    metadata: dict
    require_liveness: bool | None


class EnrollmentPipelineService:
    """
    @class EnrollmentPipelineService
    @story US-API01-002
    @subtask ST-API01-002-BE-10
    @contract C-API01-01
    In plain words: `enroll(command)` returns the result dict the presenter reads, or raises the refusal. One log row is written
    for every call, accepted, refused or failed.
    @dependencies EnrolRequirementPolicy, CaptureStageService, FaceEmbedderPort, EnrollmentPort, CallRecordService
    Class RTM: US-API01-002 | ST-API01-002-BE-10 | C-API01-01
    """

    def __init__(self, requirement: EnrolRequirementPolicy, capture: CaptureStageService, embedder: FaceEmbedderPort,
                 store: EnrollmentPort, records: CallRecordService, scope_factory: Any, request_id: Any = None, duplicates: Any = None) -> None:
        self._req, self._capture, self._embedder, self._store, self._records = requirement, capture, embedder, store, records
        self._scope, self._request_id = scope_factory, request_id or (lambda: "")
        self._duplicates = duplicates  # R105: a DuplicateFaceService, or None for no duplicate check

    async def enroll(self, command: EnrollInput) -> dict:
        """
        @method EnrollmentPipelineService.enroll
        @story US-API01-002
        """
        started, timings = time.perf_counter(), {}
        try:
            result = await self._run(command, timings)
        except BaseApiException as refusal:
            timings["total"] = round((time.perf_counter() - started) * 1000, 1)
            await self._write(command, "refused" if isinstance(refusal, PhotoRejectedException) else "failed", refusal.code, timings)
            raise
        timings["total"] = round((time.perf_counter() - started) * 1000, 1)
        await self._write(command, "enrolled", None, timings, result["_old"], result["template_version"], result["quality"], len(command.photos))
        return {k: v for k, v in result.items() if k != "_old"}

    async def _run(self, command: EnrollInput, timings: dict) -> dict:
        await self._req.prepare(command.tenant_id)
        need = self._req.effective(command.tenant_id, command.require_liveness, len(command.photos))
        step = time.perf_counter()
        seen = await asyncio.to_thread(
            self._capture.run,
            command.tenant_id, list(command.photos), command.ir_image, command.challenge_id, need.liveness_on,
            group_id=command.group_id,
        )
        timings["capture"] = round((time.perf_counter() - step) * 1000, 1)
        step = time.perf_counter()
        embedding = await asyncio.to_thread(self._embedder.embed, seen.best_image)
        timings["embed"] = round((time.perf_counter() - step) * 1000, 1)
        await self._refuse_duplicate(command, embedding.vector)
        step = time.perf_counter()
        stored = await self._store.store(StoreCommand(
            scope=self._scope(command), group_id=command.group_id, external_user_id=command.external_user_id, full_name=command.full_name,
            metadata=command.metadata, vector=embedding.vector, model_version=embedding.model_version, quality=dict(seen.figures)))
        timings["store"] = round((time.perf_counter() - step) * 1000, 1)
        quality = {name: seen.figures.get(name, 0) for name in QUALITY_NAMES}
        live = {"is_live": seen.live.is_live, "tier": seen.live.tier, "score": seen.live.score, "reason": None}
        return {"enrolled": True, "external_user_id": command.external_user_id, "group_id": command.group_id,
                "template_version": stored.template_version, "quality": quality, "liveness": live, "_old": stored.replaced_version}

    async def _refuse_duplicate(self, command: EnrollInput, vector: tuple[float, ...]) -> None:
        """
        @method EnrollmentPipelineService._refuse_duplicate
        @story US-API01-016
        A face that already belongs to another active employee of the tenant is refused (DUPLICATE_FACE_DETECTED) before anything is saved.
        """
        if self._duplicates is not None and await self._duplicates.is_duplicate(self._scope(command), command.group_id, command.external_user_id, vector):
            raise PhotoRejectedException("DUPLICATE_FACE_DETECTED", "This face is already enrolled under another ID.", "Contact the administrator.")

    async def _write(self, command: EnrollInput, outcome: str, code: str | None, timings: dict, old: int | None = None,
                     new: int | None = None, figures: dict | None = None, photos: int = 0) -> None:
        await self._records.record(command.tenant_id, command.key_id, command.group_id, outcome, self._request_id(), timings, code,
                                   old_version=old, new_version=new, gate_figures=figures or {}, photos_count=photos or len(command.photos),
                                   is_test=SandboxKeyPolicy.is_test_key(command.key_id))
