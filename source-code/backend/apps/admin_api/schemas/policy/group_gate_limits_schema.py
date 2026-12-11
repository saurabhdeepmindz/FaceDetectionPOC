"""
@file     apps/admin_api/schemas/policy/group_gate_limits_schema.py
@module   Presence gate
@description
  The body of the save of one group's gate limits.
  In plain words: `limits` is a small set of named numbers; the names and ranges are checked by the service, so an unknown name or a number out of range comes back as a 400 that names the field.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R122)
@lld-synced v0.1
@status   built
@story    US-API04-004
@subtask  ST-API04-004-BE-03
@contract C-API04-04
@owasp    A03
"""
from typing import Any

from pydantic import Field

from libs.common import StrictRequestModel


class GroupGateLimitsSchema(StrictRequestModel):
    """
    @class GroupGateLimitsSchema
    @story US-API04-004
    @subtask ST-API04-004-BE-03
    In plain words: only `limits` is allowed, with at most 8 entries.
    """

    limits: dict[str, Any] = Field(max_length=8)
