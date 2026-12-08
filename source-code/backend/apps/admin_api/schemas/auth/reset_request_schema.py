"""
@file     apps/admin_api/schemas/auth/reset_request_schema.py
@module   Admin API
@description
  The body of a reset request.
  In plain words: a username (1 to 254 plain characters, no control characters) and a kind (password, second_factor or both; password when left out); any other field is refused.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-010
@subtask  ST-LGN01-010-BE-02
@contract C-LGN01-10
@owasp   A03 AC-SEC-LGN-01-13
"""
from typing import Literal

from pydantic import StrictStr, field_validator

from libs.common import StrictRequestModel


class ResetRequestSchema(StrictRequestModel):
    """
    @class ResetRequestSchema
    @story US-LGN01-010
    @subtask ST-LGN01-010-BE-02
    @contract C-LGN01-10
    @owasp A03 AC-SEC-LGN-01-13
    In plain words: `username` is text of 1 to 254 characters with no control character; `kind` is one of three words. Nothing else is taken.
    @dependencies StrictRequestModel
    Class RTM: US-LGN01-010 | ST-LGN01-010-BE-02 | C-LGN01-10 | A03 AC-SEC-LGN-01-13
    """

    username: StrictStr
    kind: Literal["password", "second_factor", "both"] = "password"

    @field_validator("username")
    @classmethod
    def validate_username(cls, value: str) -> str:
        """@method ResetRequestSchema.validate_username  The form only; whether the account exists is never said."""
        if not 1 <= len(value.strip()) <= 254 or any(ord(c) < 32 or ord(c) == 127 for c in value):
            raise ValueError("username must be 1 to 254 plain characters")
        return value.strip()
