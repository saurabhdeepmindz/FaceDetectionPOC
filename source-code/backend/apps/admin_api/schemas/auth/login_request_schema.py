"""
@file     apps/admin_api/schemas/auth/login_request_schema.py
@module   Access control
@description
  LoginRequestSchema: the body of the sign-in call (step 1).
  In plain words: username and password must be text of a fixed length; markup and quotes stay plain text; the refusal names the wrong field.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/login_request_schema.py
@lld-synced v0.1
@status   built
@story    US-LGN01-001
@subtask  ST-LGN01-001-BE-02
@contract C-LGN01-01
"""
from pydantic import ConfigDict, StrictStr, field_validator

from libs.common import StrictRequestModel

USERNAME_MAX = 254
PASSWORD_MAX = 256  # the longest password the hash service accepts


class LoginRequestSchema(StrictRequestModel):
    """
    @class LoginRequestSchema
    @story US-LGN01-001
    @subtask ST-LGN01-001-BE-02
    @contract C-LGN01-01
    @owasp A03 AC-SEC-LGN-01-13
    In plain words: `username` 1 to 254 characters and `password` 1 to 256, both strict text (a number or a list is refused with the field named);
    no markup is removed or changed, so what is typed is what is compared. Any other field is refused.
    @dependencies StrictRequestModel
    Class RTM: US-LGN01-001 | ST-LGN01-001-BE-02 | C-LGN01-01 | A03 AC-SEC-LGN-01-13
    """

    model_config = ConfigDict(str_strip_whitespace=False)  # a password may start or end with a space; the account lookup trims the user name itself

    username: StrictStr
    password: StrictStr

    @field_validator("username")
    @classmethod
    def validate_username(cls, value: str) -> str:
        """@method LoginRequestSchema.validate_username  Not empty and at most 254 characters."""
        if not 1 <= len(value) <= USERNAME_MAX:
            raise ValueError("username must be 1 to 254 characters")
        return value

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        """@method LoginRequestSchema.validate_password  Not empty and at most 256 characters; not trimmed (spaces may be part of it)."""
        if not 1 <= len(value) <= PASSWORD_MAX:
            raise ValueError("password must be 1 to 256 characters")
        return value
