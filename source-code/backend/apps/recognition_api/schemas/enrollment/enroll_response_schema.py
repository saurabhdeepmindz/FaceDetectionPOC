"""
@file     apps/recognition_api/schemas/enrollment/enroll_response_schema.py
@module   Device API: enrolment
@description
  The reply of `POST /v1/faces/enroll`: `enrolled`, the template version, the quality figures and the live-person result, in the standard envelope.
  In plain words: named fields only; a template, a photo or a secret has no field to ride in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/apps/recognition_api/schemas/enrollment/enroll_response_schema.py
@lld-synced v0.1
@status   built
@story    US-API01-001
@subtask  ST-API01-001-BE-04
@contract C-API01-01
"""

from collections.abc import Mapping
from typing import Any, Literal

from pydantic import ConfigDict, Field

from libs.common import StrictRequestModel


class QualityFigures(StrictRequestModel):
    """The figures of the photo gate (names suggested in Appendix B 11 of the HLD annex)."""

    model_config = ConfigDict(frozen=True)
    face_height_pct: float
    face_center_offset_pct: float
    yaw: float
    pitch: float
    roll: float
    faces_found: int = Field(ge=0)
    background_faces_ignored: int = Field(ge=0)


class LivenessResult(StrictRequestModel):
    """Which live-person tier ran and what it found."""

    model_config = ConfigDict(frozen=True)
    is_live: bool
    tier: Literal["burst", "single", "infrared", "none"]
    score: float | None = None
    reason: str | None = Field(default=None, max_length=64)


class EnrollData(StrictRequestModel):
    model_config = ConfigDict(frozen=True)
    enrolled: bool
    external_user_id: str
    group_id: str
    template_version: int = Field(ge=1)
    quality: QualityFigures
    liveness: LivenessResult


class EnrollResponse(StrictRequestModel):
    """
    @class EnrollResponse
    @story US-API01-001
    @subtask ST-API01-001-BE-04
    @contract C-API01-01
    In plain words: `{request_id, outcome: "enrolled", data, error: null}`. `from_result(result, request_id)` reads only the named
    fields of the pipeline result (a mapping or an object); anything else on it (a template, a vector, a photo) is left behind.
    @dependencies none
    Class RTM: US-API01-001 | ST-API01-001-BE-04 | C-API01-01
    """

    model_config = ConfigDict(frozen=True)
    request_id: str
    outcome: Literal["enrolled"] = "enrolled"
    data: EnrollData
    error: None = None

    @classmethod
    def from_result(cls, result: Any, request_id: str) -> "EnrollResponse":
        """
        @method EnrollResponse.from_result
        @story US-API01-001
        """
        quality, live = _part(result, "quality"), _part(result, "liveness")
        data = EnrollData(
            enrolled=bool(_get(result, "enrolled")), external_user_id=_get(result, "external_user_id"), group_id=_get(result, "group_id"),
            template_version=_get(result, "template_version"),
            quality=QualityFigures(**{name: _get(quality, name) for name in QualityFigures.model_fields}),
            liveness=LivenessResult(**{name: _get(live, name, None) for name in LivenessResult.model_fields}))
        return cls(request_id=request_id, data=data)


def _get(source: Any, name: str, *default: Any) -> Any:
    if isinstance(source, Mapping):
        return source[name] if name in source or not default else default[0]
    return getattr(source, name, *default)


def _part(result: Any, name: str) -> Any:
    return _get(result, name)
