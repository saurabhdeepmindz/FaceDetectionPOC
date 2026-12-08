"""
@file     apps/admin_api/schemas/auth/code_request_schema.py
@module   Access control
@description
  CodeRequestSchema: the body of the code call (step 2).
  In plain words: exactly six digits, and an optional page to return to of at most 200 characters; the refusal names the field.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/code_request_schema.py
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-02
@contract C-LGN01-02
"""
import re

from pydantic import ConfigDict, StrictStr, field_validator

from libs.common import StrictRequestModel

CODE = re.compile(r"[0-9]{6}\Z", re.ASCII)
RETURN_TO_MAX = 200


class CodeRequestSchema(StrictRequestModel):
    """
    @class CodeRequestSchema
    @story US-LGN01-002
    @subtask ST-LGN01-002-BE-02
    @contract C-LGN01-02
    @owasp A03 AC-SEC-LGN-01-05
    In plain words: `code` is exactly six ASCII digits (letters, spaces, other digit alphabets are refused); `return_to` is optional text of at most 200 characters
    (whether it may be used is decided later by ReturnPathPolicy). Any other field is refused.
    @dependencies StrictRequestModel
    Class RTM: US-LGN01-002 | ST-LGN01-002-BE-02 | C-LGN01-02 | A03 AC-SEC-LGN-01-05
    """

    model_config = ConfigDict(str_strip_whitespace=False)  # a code with a space is refused, not trimmed into a valid one

    code: StrictStr
    return_to: StrictStr | None = None

    @field_validator("code")
    @classmethod
    def validate_code(cls, value: str) -> str:
        """@method CodeRequestSchema.validate_code  Six digits 0 to 9 and nothing else."""
        if CODE.match(value) is None:
            raise ValueError("code must be exactly six digits")
        return value

    @field_validator("return_to")
    @classmethod
    def validate_return_to(cls, value: str | None) -> str | None:
        """@method CodeRequestSchema.validate_return_to  At most 200 characters."""
        if value is not None and len(value) > RETURN_TO_MAX:
            raise ValueError("return_to must be at most 200 characters")
        return value
