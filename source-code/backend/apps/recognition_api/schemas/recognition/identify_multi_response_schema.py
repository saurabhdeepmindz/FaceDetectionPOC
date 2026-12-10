"""
@file     apps/recognition_api/schemas/recognition/identify_multi_response_schema.py
@module   Device API: recognition
@description
  The reply of POST /v1/faces/identify-multi: one entry for every face that was checked.
  In plain words: how many faces were found and checked, and for each its place in the photo, the outcome, and (for a match) the outside employee id and the similarity. No candidate list, no template and no name leave the call.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.2.md
@pseudo-source none (R112)
@lld-synced v0.2
@status   built
@story    US-API02-019
@subtask  ST-API02-019-BE-03
@contract C-API02-04
"""
from typing import Any, Literal

from pydantic import ConfigDict, Field

from libs.common import StrictRequestModel


class FaceBox(StrictRequestModel):
    """The face's place in the photo as shares of its width and height (0 to 1)."""

    model_config = ConfigDict(frozen=True)
    left: float = Field(ge=0.0, le=1.0)
    top: float = Field(ge=0.0, le=1.0)
    width: float = Field(ge=0.0, le=1.0)
    height: float = Field(ge=0.0, le=1.0)


class FaceLiveness(StrictRequestModel):
    model_config = ConfigDict(frozen=True)
    is_live: bool
    tier: str | None = None


class FaceEntry(StrictRequestModel):
    """One checked face. `external_user_id` only when matched; `code` only when refused (the same reason codes as a single check)."""

    model_config = ConfigDict(frozen=True)
    index: int = Field(ge=1)
    box: FaceBox
    outcome: Literal["matched", "not_matched", "refused"]
    external_user_id: str | None = None
    similarity: float | None = Field(default=None, ge=0.0, le=1.0)
    ambiguous_match: bool | None = None
    liveness: FaceLiveness | None = None
    code: str | None = None


class IdentifyMultiData(StrictRequestModel):
    model_config = ConfigDict(frozen=True)
    faces_detected: int = Field(ge=0)
    faces_checked: int = Field(ge=0)
    faces_not_checked: int = Field(ge=0)
    matched_count: int = Field(ge=0)
    faces: list[FaceEntry]


class IdentifyMultiResponse(StrictRequestModel):
    """
    @class IdentifyMultiResponse
    @story US-API02-019
    @subtask ST-API02-019-BE-03
    @contract C-API02-04
    In plain words: `{request_id, outcome: "matched" | "not_matched", data, error: null}`; `outcome` is matched when at least one face matched.
    @dependencies FaceEntry
    Class RTM: US-API02-019 | ST-API02-019-BE-03 | C-API02-04
    """

    model_config = ConfigDict(frozen=True)
    request_id: str
    outcome: Literal["matched", "not_matched"]
    data: IdentifyMultiData
    error: None = None

    @classmethod
    def from_result(cls, result: dict[str, Any], request_id: str) -> "IdentifyMultiResponse":
        """
        @method IdentifyMultiResponse.from_result
        @story US-API02-019
        Reads named fields only.
        """
        data = IdentifyMultiData.model_validate({k: result[k] for k in ("faces_detected", "faces_checked", "faces_not_checked", "matched_count", "faces")})
        return cls(request_id=request_id, outcome="matched" if data.matched_count else "not_matched", data=data)
