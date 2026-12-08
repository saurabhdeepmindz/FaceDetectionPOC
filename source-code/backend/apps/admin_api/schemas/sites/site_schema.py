"""
@file     apps/admin_api/schemas/sites/site_schema.py
@module   Admin API
@description
  The bodies of the sites routes.
  In plain words: add takes a name; change takes exactly one of a name or a state; nothing else is accepted.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-04
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-TEN04-002, US-TEN04-003, US-TEN04-004
@subtask  ST-TEN04-002-BE-01
@contract C-TEN04-01
@owasp   A01 A03 AC-SEC-TEN-11-01
"""
from pydantic import Field, StrictStr, model_validator

from libs.common import StrictRequestModel


class SiteAddSchema(StrictRequestModel):
    """
    @class SiteAddSchema
    @story US-TEN04-002
    @subtask ST-TEN04-002-BE-01
    In plain words: `name` (up to 200 characters here; the service holds the 3 to 60 rule).
    """

    name: StrictStr = Field(min_length=1, max_length=200)


class SiteChangeSchema(StrictRequestModel):
    """
    @class SiteChangeSchema
    @story US-TEN04-003, US-TEN04-004
    @subtask ST-TEN04-002-BE-01
    In plain words: exactly one of `name` (rename) or `state` (`active` or `deactivated`).
    """

    name: StrictStr | None = Field(default=None, max_length=200)
    state: StrictStr | None = Field(default=None, max_length=16)

    @model_validator(mode="after")
    def _one_of(self) -> "SiteChangeSchema":
        if (self.name is None) == (self.state is None):
            raise ValueError("send exactly one of name or state")
        return self
