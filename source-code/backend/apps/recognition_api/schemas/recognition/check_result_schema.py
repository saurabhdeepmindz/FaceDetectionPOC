"""
@file     apps/recognition_api/schemas/recognition/check_result_schema.py
@module   Device API: terminal result
@description
  The result block of a verify or identify reply, written for the terminal to show.
  In plain words: a decision, a short reason when there is no match, and a message and hint to show; no attendance, shift or late field exists, so none can be sent.
@author   Project team
@version  0.1.0
@lld      EPIC-API-05
@lld-file docs/modules/API/lld/EPIC-API-05/LLD-EPIC-API-05-rest-contract-and-terminal-link-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API05-012
@contract C-API05-11
@subtask  ST-API05-012-BE-01
"""
from typing import Literal

from pydantic import ConfigDict

from libs.common import StrictRequestModel


class CheckResult(StrictRequestModel):
    """
    @class CheckResult
    @story US-API05-012
    @subtask ST-API05-012-BE-01
    @contract C-API05-11
    In plain words: `decision` is matched or not_matched; `reason` is empty for a match and a fixed code for a completed non-match; `message` and `hint` are plain text a terminal may show as they are.
    @dependencies StrictRequestModel
    Class RTM: US-API05-012 | ST-API05-012-BE-01 | C-API05-11
    """

    model_config = ConfigDict(frozen=True)
    decision: Literal["matched", "not_matched"]
    reason: Literal["BELOW_THRESHOLD", "NO_MATCH_IN_GROUP"] | None = None
    message: str
    hint: str | None = None
