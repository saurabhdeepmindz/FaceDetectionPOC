"""
@file     apps/admin_api/schemas/keys/key_create_schema.py
@module   Admin API
@description
  Request body of the create-key call.
  In plain words: a name and a list of scopes; nothing else is accepted (the tenant comes from the session, never from the body).
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-05
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN05-002
@subtask  ST-TEN05-002-BE-01
@contract C-TEN05-01
@owasp   A04 AC-SEC-TEN-05-01
"""
from pydantic import Field, StrictStr

from libs.common import StrictRequestModel


class KeyCreateSchema(StrictRequestModel):
    """
    @class KeyCreateSchema
    @story US-TEN05-002
    @subtask ST-TEN05-002-BE-01
    In plain words: `label` (up to 100 characters) and `scopes` (up to 10 names); the service checks each name.
    """

    label: StrictStr = Field(min_length=1, max_length=100)
    scopes: list[StrictStr] = Field(min_length=1, max_length=10)
