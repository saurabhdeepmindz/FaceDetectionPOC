"""
@file     apps/admin_api/schemas/auth/set_password_request_schema.py
@module   Session and credentials
@description
  Request body of the set-password step.
  In plain words: the new password and its repeat are text of 1 to 1024 characters and must be equal; anything else is refused before the service sees it.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/set_password_request_schema.py
@lld-synced v0.1
@status   built
@story    US-LGN01-008
@subtask  ST-LGN01-008-BE-02
@contract C-LGN01-07
@owasp   A03 AC-SEC-LGN-01-13
"""
from pydantic import ConfigDict, Field, StrictStr, model_validator

from libs.common import StrictRequestModel

MAX_CHARS = 1024


class SetPasswordRequestSchema(StrictRequestModel):
    """
    @class SetPasswordRequestSchema
    @story US-LGN01-008
    @subtask ST-LGN01-008-BE-02
    @contract C-LGN01-07
    @owasp A03 AC-SEC-LGN-01-13
    In plain words: `new_password` and `repeat_password` are text of 1 to 1024 characters (not trimmed, spaces may be part of a password); a wrong type or a longer text is
    refused with the field named; a different repeat is refused too. The password rules themselves (length 12, list, history) belong to the policy, not here.
    @dependencies StrictRequestModel
    Class RTM: US-LGN01-008 | ST-LGN01-008-BE-02 | C-LGN01-07 | A03 AC-SEC-LGN-01-13
    """

    model_config = ConfigDict(str_strip_whitespace=False, str_max_length=MAX_CHARS)

    new_password: StrictStr = Field(min_length=1, max_length=MAX_CHARS)
    repeat_password: StrictStr = Field(min_length=1, max_length=MAX_CHARS)

    @model_validator(mode="after")
    def validate_match(self) -> "SetPasswordRequestSchema":
        """@method SetPasswordRequestSchema.validate_match  The two texts are the same, else the repeat field is refused (the value is not echoed)."""
        if self.new_password != self.repeat_password:
            raise ValueError("repeat_password must equal new_password")
        return self
