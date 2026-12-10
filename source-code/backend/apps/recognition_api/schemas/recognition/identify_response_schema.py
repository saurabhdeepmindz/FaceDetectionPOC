"""
@file     apps/recognition_api/schemas/recognition/identify_response_schema.py
@module   Device API: recognition
@description
  The reply of `POST /v1/faces/identify`: the decision, the best match, the candidates the key may see, the live-person result and the timings.
  In plain words: named fields only; no vector or template has a field.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/schemas/recognition/identify_response_schema.py
@lld-synced v0.1
@status   built
@story    US-API02-003
@subtask  ST-API02-003-BE-02
@contract C-API02-02
"""

from typing import Any, Literal

from pydantic import ConfigDict, Field

from apps.recognition_api.schemas.enrollment.enroll_response_schema import LivenessResult
from apps.recognition_api.schemas.recognition.check_result_schema import CheckResult
from libs.common import StrictRequestModel


class Candidate(StrictRequestModel):
    """A candidate as the caller may see it: the employee id and the similarity (0.0 to 1.0)."""

    model_config = ConfigDict(frozen=True)
    external_user_id: str
    similarity: float = Field(ge=0.0, le=1.0)


class IdentifyData(StrictRequestModel):
    model_config = ConfigDict(frozen=True)
    matched: bool
    best_match: Candidate | None = None
    best_similarity: float = Field(ge=0.0, le=1.0)
    ambiguous_match: bool = False  # R108: the runner-up is within the margin of the best; the terminal may ask for a second check
    candidates: list[Candidate] = Field(default_factory=list)
    background_faces_ignored: int = Field(ge=0)
    liveness: LivenessResult
    timings_ms: dict[str, float]
    checks_not_run: list[str] = Field(default_factory=list)
    result: CheckResult | None = None  # the block a terminal shows (R92)


class IdentifyResponse(StrictRequestModel):
    """
    @class IdentifyResponse
    @story US-API02-003
    @subtask ST-API02-003-BE-02
    @contract C-API02-02
    In plain words: `{request_id, outcome: "matched" | "not_matched", data, error: null}`; `from_result` reads named fields only.
    @dependencies Candidate, LivenessResult
    Class RTM: US-API02-003 | ST-API02-003-BE-02 | C-API02-02
    """

    model_config = ConfigDict(frozen=True)
    request_id: str
    outcome: Literal["matched", "not_matched"]
    data: IdentifyData
    error: None = None

    @classmethod
    def from_result(cls, shaped: dict[str, Any], request_id: str) -> "IdentifyResponse":
        """
        @method IdentifyResponse.from_result
        @story US-API02-003
        `shaped` is the dict the presenter built from named fields.
        """
        data = IdentifyData.model_validate(shaped)
        return cls(request_id=request_id, outcome="matched" if data.matched else "not_matched", data=data)
