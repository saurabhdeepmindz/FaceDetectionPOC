"""
@file     libs/pipeline/services/multi_face_identify_service.py
@module   Device API: recognition
@description
  Identifies every face of one photo: finds the faces, cuts each out and puts it through the normal identify check on its own.
  In plain words: a group or doorway photo gives one answer per face (matched, not matched or refused), biggest face first, at most a set number of faces; each face is checked for a live person and counted and logged like a single identify call.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.2.md
@pseudo-source none (R112)
@lld-synced v0.2
@status   built
@story    US-API02-019
@subtask  ST-API02-019-BE-02
@contract C-API02-04
@owasp    A04 AC-SEC-API-02-23
"""
import base64
from dataclasses import dataclass
from typing import Any

from libs.common import BaseApiException, RejectionReplyPolicy, ServiceUnavailableException
from libs.ml_runtime import InvalidImageException
from libs.pipeline.errors.photo_rejected_exception import PhotoRejectedException

NO_FACE = "NO_FACE"


@dataclass(frozen=True)
class MultiCommand:
    """What the route gives: the tenant and key from the guard, the group, one photo (base64) and an optional threshold."""

    tenant_id: str
    key_id: str
    group_id: str
    photos: tuple[str, ...]
    threshold: float | None = None


@dataclass(frozen=True)
class FaceCommand:
    """One face as an identify command: its own crop as the only photo, no challenge, one candidate, and never a head-turn challenge (a crowd cannot be asked to turn)."""

    tenant_id: str
    key_id: str
    group_id: str
    photos: tuple[str, ...]
    threshold: float | None
    ir_image: str | None = None
    challenge_id: str | None = None
    top_k: int | None = 1
    allow_challenge: bool = False


class MultiFaceIdentifyService:
    """
    @class MultiFaceIdentifyService
    @story US-API02-019
    @subtask ST-API02-019-BE-02
    @contract C-API02-04
    @owasp A04 AC-SEC-API-02-23
    In plain words: `await identify_many(command)` returns `{faces_detected, faces_checked, faces_not_checked, matched_count, faces: [...]}`. A photo with no usable face is refused NO_FACE. A face
    the gate or the live-person check refuses is an entry with `outcome: "refused"` and its reason code, not a failure of the call; a failing model or store is a failure of the call (503).
    One identify call, and so one allowance count and one log row, is made for every face that is checked.
    @dependencies ImageDecoderPort, FaceDetectorPort, FaceCropperService, the identify pipeline
    Class RTM: US-API02-019 | ST-API02-019-BE-02 | C-API02-04 | A04 AC-SEC-API-02-23
    """

    def __init__(self, decoder: Any, detector: Any, cropper: Any, pipeline: Any, max_faces: int = 8, margin: float = 0.3) -> None:
        self._decoder, self._detector, self._cropper, self._pipeline = decoder, detector, cropper, pipeline
        self._max, self._margin = max(1, int(max_faces)), margin

    async def identify_many(self, command: MultiCommand) -> dict:
        """
        @method MultiFaceIdentifyService.identify_many
        @story US-API02-019
        """
        try:
            image = self._decoder.decode(base64.b64decode(command.photos[0], validate=True))
            faces = self._detector.detect(image)
        except (BaseApiException, InvalidImageException):
            raise
        except Exception:  # noqa: BLE001 - a failing model or a bad picture inside the model is the service's fault, never shown
            raise ServiceUnavailableException() from None
        crops = self._cropper.crops(image, faces, self._margin)
        if not crops:
            reply = RejectionReplyPolicy().reply_for(NO_FACE)
            raise PhotoRejectedException(reply.code, reply.message, reply.hint)
        checked = crops[: self._max]
        entries = [await self._one(i, crop, command) for i, crop in enumerate(checked, 1)]
        return {"faces_detected": len(crops), "faces_checked": len(checked), "faces_not_checked": len(crops) - len(checked),
                "matched_count": sum(1 for e in entries if e["outcome"] == "matched"), "faces": entries}

    async def _one(self, index: int, crop: Any, command: MultiCommand) -> dict:
        box = {"left": crop.left, "top": crop.top, "width": crop.width, "height": crop.height}
        one = FaceCommand(command.tenant_id, command.key_id, command.group_id, (base64.b64encode(crop.jpeg).decode("ascii"),), command.threshold)
        try:
            result = await self._pipeline.identify(one)
        except (PhotoRejectedException, InvalidImageException) as refusal:
            return {"index": index, "box": box, "outcome": "refused", "code": getattr(refusal, "code", "INVALID_IMAGE")}
        ranked = result.get("candidates") or []
        best = ranked[0] if ranked else None
        matched = bool(result.get("matched")) and best is not None
        entry = {"index": index, "box": box, "outcome": "matched" if matched else "not_matched",
                 "similarity": round(max(0.0, min(1.0, float(best["similarity"]))), 4) if best else 0.0,
                 "ambiguous_match": bool(result.get("ambiguous_match")) and matched,
                 "liveness": {"is_live": bool(result.get("liveness", {}).get("is_live", True)), "tier": result.get("liveness", {}).get("tier")}}
        if matched:
            entry["external_user_id"] = str(best["external_user_id"])
        return entry
