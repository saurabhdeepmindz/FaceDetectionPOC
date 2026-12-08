"""
@file     apps/admin_api/schemas/auth/mfa_register_request_schema.py
@module   Session and credentials
@description
  Request body of the app registration step.
  In plain words: `code` is exactly six ASCII digits, nothing else is taken.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/mfa_register_request_schema.py
@lld-synced v0.1
@status   built
@story    US-LGN01-009
@subtask  ST-LGN01-009-BE-02
@contract C-LGN01-09
@owasp   A03 AC-SEC-LGN-01-05
"""
import re

from pydantic import ConfigDict, StrictStr, field_validator

from libs.common import StrictRequestModel

CODE = re.compile(r"[0-9]{6}\Z", re.ASCII)


class MfaRegisterRequestSchema(StrictRequestModel):
    """
    @class MfaRegisterRequestSchema
    @story US-LGN01-009
    @subtask ST-LGN01-009-BE-02
    @contract C-LGN01-09
    @owasp A03 AC-SEC-LGN-01-05
    In plain words: `code` is exactly six digits 0 to 9; a space, letter, other digit alphabet or extra field is refused, not cleaned.
    @dependencies StrictRequestModel
    Class RTM: US-LGN01-009 | ST-LGN01-009-BE-02 | C-LGN01-09 | A03 AC-SEC-LGN-01-05
    """

    model_config = ConfigDict(str_strip_whitespace=False)

    code: StrictStr

    @field_validator("code")
    @classmethod
    def validate_code(cls, value: str) -> str:
        """@method MfaRegisterRequestSchema.validate_code  Six digits and nothing else."""
        if CODE.match(value) is None:
            raise ValueError("code must be six digits")
        return value
