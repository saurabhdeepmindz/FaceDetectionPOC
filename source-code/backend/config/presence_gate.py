"""
@file     config/presence_gate.py
@module   Device API: presence gate
@description
  The standard limits of the presence gate as typed settings.
  In plain words: each value has its default (HLD 12.3) and is read from configuration; a value out of range stops start-up.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/config/presence_gate.py
@lld-synced v0.1
@status   built
@story    US-API04-003
@subtask  ST-API04-003-BE-04
@contract C-API04-03
"""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class PresenceGateSettings(BaseSettings):
    """
    @class PresenceGateSettings
    @story US-API04-003
    @subtask ST-API04-003-BE-04
    @contract C-API04-03
    In plain words: environment prefix FDAPI_PRESENCE_; frozen; every limit has a range so a rule cannot be switched off by a setting.
    @dependencies pydantic-settings
    Class RTM: US-API04-003 | ST-API04-003-BE-04 | C-API04-03
    """

    model_config = SettingsConfigDict(env_prefix="FDAPI_PRESENCE_", env_file=None, extra="ignore", case_sensitive=False, frozen=True)

    min_height_pct: float = Field(default=18.0, ge=5.0, le=90.0)
    max_centre_offset_pct: float = Field(default=32.0, ge=5.0, le=100.0)
    max_yaw: float = Field(default=22.0, ge=5.0, le=90.0)
    max_pitch: float = Field(default=22.0, ge=5.0, le=90.0)
    max_roll: float = Field(default=20.0, ge=5.0, le=90.0)
    dominance_ratio: float = Field(default=1.8, ge=1.0, le=10.0)
    min_height_px: int = Field(default=80, ge=20, le=2000)
    min_confidence: float = Field(default=0.72, ge=0.3, le=1.0)
    enrol_min_height_pct: float = Field(default=20.0, ge=5.0, le=90.0)
