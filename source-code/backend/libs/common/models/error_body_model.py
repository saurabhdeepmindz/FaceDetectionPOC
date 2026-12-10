"""
@file     libs/common/models/error_body_model.py
@module   Error handling
@description
  The standard failure body {request_id, outcome, data, error:{code,message,hint}}.
  In plain words: one fixed shape for every failure; only fixed texts go in.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/error_body_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  ST-SEC01-026-BE-03
@contract C-SEC01-01
"""
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ErrorBodyModel:
    """
    @class ErrorBodyModel
    @story US-SEC01-026
    @subtask ST-SEC01-026-BE-03
    @contract C-SEC01-01
    In plain words: holds the status and the four parts of the standard failure body.
    @dependencies none
    Class RTM: US-SEC01-026 | ST-SEC01-026-BE-03 | C-SEC01-01
    """

    status: int
    request_id: str
    code: str
    message: str
    hint: str | None = None
    fields: tuple[tuple[str, str], ...] = ()
    details: dict[str, Any] | None = None  # R106: fixed, caller-safe facts of a deliberate refusal (for example the head-turn challenge); never an input value

    def to_dict(self) -> dict[str, Any]:
        """
        @method ErrorBodyModel.to_dict
        @story US-SEC01-026
        The body: request_id, outcome "error", data null, error with code, message and hint; `fields` (field and rule, never a value) only when there are some.
        """
        error: dict[str, Any] = {"code": self.code, "message": self.message, "hint": self.hint}
        if self.fields:
            error["fields"] = [{"field": field, "rule": rule} for field, rule in self.fields]
        if self.details:
            error["details"] = dict(self.details)
        return {"request_id": self.request_id, "outcome": "error", "data": None, "error": error}
