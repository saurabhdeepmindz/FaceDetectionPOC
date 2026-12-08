"""
@file     apps/admin_api/schemas/users/user_change_schema.py
@module   Admin API
@description
  Request bodies of the invite and the role change.
  In plain words: the invite takes an e-mail address (one @, no spaces, up to 254 characters) and a role name; the role change takes a role name; nothing else is accepted.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN09-002, US-PLT04-005
@subtask  ST-TEN09-002-BE-02
@contract C-LGN01-03
@owasp   A04 AC-SEC-LGN-01-03
"""
from pydantic import StrictStr, field_validator

from libs.common import StrictRequestModel

ROLE_MAX = 40


class InviteSchema(StrictRequestModel):
    """
    @class InviteSchema
    @story US-TEN09-002, US-PLT04-002
    @subtask ST-TEN09-002-BE-02
    In plain words: `username` (an address) and `role`.
    """

    username: StrictStr
    role: StrictStr

    @field_validator("username")
    @classmethod
    def _address(cls, value: str) -> str:
        v = value.strip()
        if not (3 <= len(v) <= 254) or v.count("@") != 1 or any(c.isspace() or ord(c) < 32 for c in v) or v.startswith("@") or v.endswith("@") or "." not in v.split("@")[1]:
            raise ValueError("not an address")
        return v

    @field_validator("role")
    @classmethod
    def _role(cls, value: str) -> str:
        if not 1 <= len(value) <= ROLE_MAX:
            raise ValueError("role length")
        return value


class RoleChangeSchema(StrictRequestModel):
    """
    @class RoleChangeSchema
    @story US-PLT04-005
    @subtask ST-TEN09-002-BE-02
    In plain words: `role`.
    """

    role: StrictStr

    @field_validator("role")
    @classmethod
    def _role(cls, value: str) -> str:
        if not 1 <= len(value) <= ROLE_MAX:
            raise ValueError("role length")
        return value
