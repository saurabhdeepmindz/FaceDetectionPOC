"""
@file     apps/admin_api/schemas/tenants/features_change_schema.py
@module   Tenant limits
@description
  FeaturesChangeSchema.
  In plain words: `features` is a set of capability names, each true or false; a value that is not true or false is refused; unknown names are refused by the service.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-003
@subtask  ST-PLT02-003-BE-02
@contract C-PLT02-03
"""
from pydantic import Field, StrictBool

from libs.common import StrictRequestModel


class FeaturesChangeSchema(StrictRequestModel):
    """
    @class FeaturesChangeSchema
    @story US-PLT02-003
    @subtask ST-PLT02-003-BE-02
    @contract C-PLT02-03
    In plain words: one object, `features`, with at most 10 entries; nothing else is accepted.
    """

    features: dict[str, StrictBool] = Field(max_length=10)
