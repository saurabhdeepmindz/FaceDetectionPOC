"""
@file     apps/admin_api/schemas/auth/approve_reset_schema.py
@module   Admin API
@description
  The path and header values of an approval.
  In plain words: the request id must be an identifier and the Idempotency-Key 8 to 128 letters, digits, hyphens or underscores.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-011
@subtask  ST-LGN01-011-BE-02
@contract C-LGN01-11
@owasp   A04 AC-SEC-LGN-01-11
"""
import re
import uuid

from pydantic import StrictStr, field_validator

from libs.common import StrictRequestModel

KEY = re.compile(r"[A-Za-z0-9_-]{8,128}\Z", re.ASCII)


class ApproveResetSchema(StrictRequestModel):
    """
    @class ApproveResetSchema
    @story US-LGN01-011
    @subtask ST-LGN01-011-BE-02
    @contract C-LGN01-11
    @owasp A04 AC-SEC-LGN-01-11
    In plain words: the two values an approval carries (no body): `request_id` and `idempotency_key`.
    @dependencies StrictRequestModel
    Class RTM: US-LGN01-011 | ST-LGN01-011-BE-02 | C-LGN01-11 | A04 AC-SEC-LGN-01-11
    """

    request_id: uuid.UUID
    idempotency_key: StrictStr

    @field_validator("idempotency_key")
    @classmethod
    def validate_idempotency_key(cls, value: str) -> str:
        """@method ApproveResetSchema.validate_idempotency_key  8 to 128 letters, digits, hyphens or underscores."""
        if KEY.match(value) is None:
            raise ValueError("idempotency key must be 8 to 128 letters, digits, hyphens or underscores")
        return value
