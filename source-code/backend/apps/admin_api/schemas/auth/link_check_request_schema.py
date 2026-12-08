"""
@file     apps/admin_api/schemas/auth/link_check_request_schema.py
@module   Session and credentials
@description
  LinkCheckRequestSchema.
  In plain words: the body of the link check: one token of the form the links have, and nothing else.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
@pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/apps/admin_api/schemas/auth/link_check_request_schema.py
@lld-synced v0.1
@status   built
@story    US-LGN01-007
@subtask  ST-LGN01-007-BE-02
@contract C-LGN01-06
"""
import re

from pydantic import ConfigDict, StrictStr, field_validator

from libs.common import StrictRequestModel

TOKEN = re.compile(r"[A-Za-z0-9_-]{43,200}\Z", re.ASCII)


class LinkCheckRequestSchema(StrictRequestModel):
    """
    @class LinkCheckRequestSchema
    @story US-LGN01-007
    @subtask ST-LGN01-007-BE-02
    @contract C-LGN01-06
    @owasp A03 AC-SEC-LGN-01-07
    In plain words: `token` is 43 to 200 URL-safe characters (letters, digits, `_`, `-`); anything else is refused before any lookup. Any other field is refused.
    @dependencies StrictRequestModel
    Class RTM: US-LGN01-007 | ST-LGN01-007-BE-02 | C-LGN01-06 | A03 AC-SEC-LGN-01-07
    """

    model_config = ConfigDict(str_strip_whitespace=False)

    token: StrictStr

    @field_validator("token")
    @classmethod
    def validate_token(cls, value: str) -> str:
        """@method LinkCheckRequestSchema.validate_token  The form of the token, not its truth (that is the service's check)."""
        if TOKEN.match(value) is None:
            raise ValueError("token must be 43 to 200 URL-safe characters")
        return value
