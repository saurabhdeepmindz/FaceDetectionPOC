"""
@file     apps/admin_api/schemas/auth_settings/auth_settings_schema.py
@module   Access control
@description
  The request body of the sign-in settings change.
  In plain words: the two settings as whole numbers; a name may be left out; nothing else is accepted.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-005
@subtask  ST-LGN01-005-BE-05
@contract C-LGN01-05
@owasp   A01 A03 A05
"""
from pydantic import StrictInt

from libs.common import StrictRequestModel


class AuthSettingsChangeSchema(StrictRequestModel):
    """
    @class AuthSettingsChangeSchema
    @story US-LGN01-005
    @subtask ST-LGN01-005-BE-05
    In plain words: `lock_limit` and `idle_minutes`, each a whole number or left out.
    """

    lock_limit: StrictInt | None = None
    idle_minutes: StrictInt | None = None
