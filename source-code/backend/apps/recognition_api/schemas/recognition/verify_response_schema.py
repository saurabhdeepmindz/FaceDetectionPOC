"""
@file     apps/recognition_api/schemas/recognition/verify_response_schema.py
@module   Device API: recognition
@description
  The reply of `POST /v1/faces/verify`: matched or not, the similarity, the live-person result, the gate figures and the stage timings, in the standard envelope.
  In plain words: named fields only; a template, a photo or a secret has no field to ride in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/apps/recognition_api/schemas/recognition/verify_response_schema.py
@lld-synced v0.1
@status   built
@story    US-API02-001
@subtask  ST-API02-001-BE-05
@contract C-API02-01
"""

from collections.abc import Mapping
from typing import Any, Literal

from pydantic import ConfigDict, Field

from apps.recognition_api.schemas.enrollment.enroll_response_schema import LivenessResult, QualityFigures
from apps.recognition_api.schemas.recognition.check_result_schema import CheckResult
from libs.common import StrictRequestModel


class VerifyData(StrictRequestModel):
    """The data of a completed verify call. `similarity` is 0.0 to 1.0."""

    model_config = ConfigDict(frozen=True)
    matched: bool
    external_user_id: str
    group_id: str
    similarity: float = Field(ge=0.0, le=1.0)
    threshold_used: float = Field(ge=0.0, le=1.0)
    liveness: LivenessResult
    gate: QualityFigures
    timings_ms: dict[str, float]
    checks_not_run: list[str] = Field(default_factory=list)
    result: CheckResult | None = None  # the block a terminal shows (R92)


class VerifyResponse(StrictRequestModel):
    """
    @class VerifyResponse
    @story US-API02-001
    @subtask ST-API02-001-BE-05
    @contract C-API02-01
    In plain words: `{request_id, outcome: "matched" | "not_matched", data, error: null}`. A non-match is an ordinary result (HTTP 200).
    @dependencies LivenessResult, QualityFigures
    Class RTM: US-API02-001 | ST-API02-001-BE-05 | C-API02-01
    """

    model_config = ConfigDict(frozen=True)
    request_id: str
    outcome: Literal["matched", "not_matched"]
    data: VerifyData
    error: None = None

    @classmethod
    def from_result(cls, result: Any, request_id: str) -> "VerifyResponse":
        """
        @method VerifyResponse.from_result
        @story US-API02-001
        Reads only the named fields of the pipeline result (a mapping or an object).
        """
        gate, live = _get(result, "gate"), _get(result, "liveness")
        matched = bool(_get(result, "matched"))
        data = VerifyData(
            matched=matched, external_user_id=_get(result, "external_user_id"), group_id=_get(result, "group_id"),
            similarity=_get(result, "similarity"), threshold_used=_get(result, "threshold_used"),
            liveness=LivenessResult(**{n: _get(live, n, None) for n in LivenessResult.model_fields}),
            gate=QualityFigures(**{n: _get(gate, n) for n in QualityFigures.model_fields}),
            timings_ms={str(k): float(v) for k, v in dict(_get(result, "timings_ms")).items()},
            checks_not_run=[str(c) for c in _get(result, "checks_not_run", [])])
        return cls(request_id=request_id, outcome="matched" if matched else "not_matched", data=data)


def _get(source: Any, name: str, *default: Any) -> Any:
    if isinstance(source, Mapping):
        return source[name] if name in source or not default else default[0]
    return getattr(source, name, *default)
