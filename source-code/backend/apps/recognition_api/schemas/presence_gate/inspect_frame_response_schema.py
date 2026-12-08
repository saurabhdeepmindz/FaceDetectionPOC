"""
@file     apps/recognition_api/schemas/presence_gate/inspect_frame_response_schema.py
@module   Device API: presence gate
@description
  The reply of the inspect-frame call.
  In plain words: `{request_id, outcome: ok, data: {ready, code, hint, figures}, error: null}`; only named fields.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/apps/recognition_api/schemas/presence_gate/inspect_frame_response_schema.py
@lld-synced v0.1
@status   built
@story    US-API04-005
@subtask  ST-API04-005-BE-04
@contract C-API04-05
"""

from typing import Literal

from pydantic import ConfigDict, Field

from libs.common import StrictRequestModel


class InspectFigures(StrictRequestModel):
    model_config = ConfigDict(frozen=True)
    face_height_pct: float
    face_center_offset_pct: float
    yaw: float
    pitch: float
    roll: float
    faces_found: int
    background_faces_ignored: int


class InspectData(StrictRequestModel):
    model_config = ConfigDict(frozen=True)
    ready: bool
    code: str | None = Field(default=None, max_length=64)
    hint: str = Field(max_length=120)
    figures: InspectFigures


class InspectFrameResponse(StrictRequestModel):
    """
    @class InspectFrameResponse
    @story US-API04-005
    @subtask ST-API04-005-BE-04
    @contract C-API04-05
    In plain words: the shape of the reply; the call always answers HTTP 200 with the code and a hint when the frame is not ready.
    @dependencies none
    Class RTM: US-API04-005 | ST-API04-005-BE-04 | C-API04-05
    """

    model_config = ConfigDict(frozen=True)
    request_id: str
    outcome: Literal["ok"] = "ok"
    data: InspectData
    error: None = None
