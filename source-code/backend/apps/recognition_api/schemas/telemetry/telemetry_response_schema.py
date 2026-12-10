"""
@file     apps/recognition_api/schemas/telemetry/telemetry_response_schema.py
@module   Device API: telemetry
@description
  The reply of the key-based telemetry routes, in the standard envelope.
  In plain words: `{request_id, outcome, data, error}`; the figures are the same as the console Dashboard returns.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-01
@pseudo-source none (R87)
@lld-synced v0.1
@status   built
@story    US-TEN01-003
@subtask  ST-TEN01-003-BE-15
"""
from typing import Any

from libs.common import StrictRequestModel


class TelemetryResponse(StrictRequestModel):
    """The envelope of `GET /v1/telemetry/summary` and `/series`."""

    request_id: str
    outcome: str
    data: dict[str, Any]
    error: None = None
