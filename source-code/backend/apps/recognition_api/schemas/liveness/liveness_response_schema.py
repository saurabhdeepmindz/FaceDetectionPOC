"""
@file     apps/recognition_api/schemas/liveness/liveness_response_schema.py
@module   Device API: live person
@description
  The reply of `POST /v1/faces/liveness`: the verdict, the tier, a score band and the reason code; the signals only when the key may see them.
  In plain words: named fields only; no employee, similarity or photo has a field.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/apps/recognition_api/schemas/liveness/liveness_response_schema.py
@lld-synced v0.1
@status   built
@story    US-API03-001
@subtask  ST-API03-001-BE-04
@contract C-API03-01
"""

from typing import Literal

from pydantic import ConfigDict, Field

from libs.common import StrictRequestModel
from libs.liveness import LivenessVerdict


class LivenessData(StrictRequestModel):
    model_config = ConfigDict(frozen=True)
    is_live: bool
    tier: Literal["burst", "single", "infrared"]
    score_band: Literal["low", "borderline", "high"]
    reason_code: str = Field(max_length=64)
    weaker_check: bool = False
    infrared_ignored: bool = False
    signals: dict[str, float] | None = None


class LivenessResponse(StrictRequestModel):
    """
    @class LivenessResponse
    @story US-API03-001
    @subtask ST-API03-001-BE-04
    @contract C-API03-01
    In plain words: `{request_id, outcome: "live" | "not_live", data, error: null}`; `from_verdict` keeps only named fields.
    @dependencies LivenessVerdict
    Class RTM: US-API03-001 | ST-API03-001-BE-04 | C-API03-01
    """

    model_config = ConfigDict(frozen=True)
    request_id: str
    outcome: Literal["live", "not_live"]
    data: LivenessData
    error: None = None

    @classmethod
    def from_verdict(cls, verdict: LivenessVerdict, request_id: str, band: str, signals: dict[str, float] | None) -> "LivenessResponse":
        """
        @method LivenessResponse.from_verdict
        @story US-API03-001
        `band` is the score band chosen by the presenter; `signals` is None unless the key may see them.
        """
        data = LivenessData(is_live=verdict.is_live, tier=verdict.tier, score_band=band, reason_code=verdict.code, weaker_check=verdict.weaker_tier,
                            infrared_ignored=verdict.infrared_ignored, signals=signals)
        return cls(request_id=request_id, outcome="live" if verdict.is_live else "not_live", data=data)
