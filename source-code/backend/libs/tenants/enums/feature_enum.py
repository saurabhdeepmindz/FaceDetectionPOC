"""
@file     libs/tenants/enums/feature_enum.py
@module   Tenant limits
@description
  Feature: the two optional capabilities a tenant can have switched on.
  In plain words: infrared and standalone live-person check; the text values are the ones stored in tenant_features.
@author   Project team
@version  0.1.0
@lld      EPIC-PLT-02
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-PLT02-007
@subtask  ST-PLT02-007-BE-01
"""
from enum import StrEnum


class Feature(StrEnum):
    """
    @class Feature
    @story US-PLT02-007
    @subtask ST-PLT02-007-BE-01
    In plain words: the capabilities that can be switched on or off for a tenant. Both start off (a tenant gets only what it bought).
    @dependencies none
    Class RTM: US-PLT02-007 | ST-PLT02-007-BE-01 | no contract
    """

    INFRARED = "infrared"
    STANDALONE_LIVENESS = "standalone_liveness"
