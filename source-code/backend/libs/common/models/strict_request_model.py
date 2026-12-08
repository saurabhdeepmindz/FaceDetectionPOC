"""
@file     libs/common/models/strict_request_model.py
@module   Input handling
@description
  Base of every request schema: unknown fields are refused, text is trimmed, control characters are refused, every string has a length limit.
  In plain words: a request is accepted only with the fields the schema names, as clean text.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/libs/common/models/strict_request_model.py
@lld-synced v0.1
@status   built
@story    US-SEC01-005
@subtask  ST-SEC01-005-BE-01
@owasp   A03 AC-SEC-PLT-12
"""
import unicodedata
from typing import Any

from pydantic import BaseModel, ConfigDict, field_validator

MAX_STRING = 1024
_BAD = {"Cc", "Cf", "Zl", "Zp"}  # control, format (bidirectional and zero-width marks), line and paragraph separators


class StrictRequestModel(BaseModel):
    """
    @class StrictRequestModel
    @story US-SEC01-005
    @subtask ST-SEC01-005-BE-01
    @owasp A03 AC-SEC-PLT-12
    In plain words: extend this class for every request body: `extra=forbid`, text trimmed, no control characters,
    strings up to 1024 characters unless a field sets its own limit.
    @dependencies pydantic
    Class RTM: US-SEC01-005 | ST-SEC01-005-BE-01 | no contract | A03 AC-SEC-PLT-12
    """

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True, str_max_length=MAX_STRING)

    @field_validator("*", mode="before")
    @classmethod
    def reject_control_characters(cls, value: Any) -> Any:
        """
        @method StrictRequestModel.reject_control_characters
        @story US-SEC01-005
        Refuses a text with a control, format or separator character, in any nested list or object too.
        Tab, line feed and carriage return are refused as well; a field that needs several lines is its own type.
        """
        cls._check(value)
        return value

    @classmethod
    def _check(cls, value: Any) -> None:
        if isinstance(value, str):
            if any(unicodedata.category(c) in _BAD for c in value):
                raise ValueError("control characters are not allowed")
        elif isinstance(value, dict):
            for key, item in value.items():
                cls._check(key)
                cls._check(item)
        elif isinstance(value, (list, tuple, set, frozenset)):
            for item in value:
                cls._check(item)
