"""
@file     config/policy.py
@module   Match policy
@description
  PolicySettings: the platform floor of the live-person pass mark.
  In plain words: environment prefix FDAPI_POLICY_; frozen. `liveness_floor_pct` is the lowest pass mark (in hundredths) a tenant may hold; the default is 45 and the platform may set 30 to 58. The standard pass mark stays 0.58.
@author   Project team
@version  0.1.0
@lld      EPIC-TEN-06
@pseudo-source none (R133)
@lld-synced v0.1
@status   built
@story    US-API03-030
@subtask  ST-API03-030-BE-01
"""
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class PolicySettings(BaseSettings):
    """
    @class PolicySettings
    @story US-API03-030
    @subtask ST-API03-030-BE-01
    In plain words: read once when the service starts (the catalogue and the policy ranges use the same value); a value outside 30 to 58 stops the start.
    @dependencies pydantic-settings
    Class RTM: US-API03-030 | ST-API03-030-BE-01 | no contract
    """

    model_config = SettingsConfigDict(env_prefix="FDAPI_POLICY_", env_file=None, extra="ignore", case_sensitive=False, frozen=True)

    liveness_floor_pct: int = Field(default=45, ge=30, le=58)

    @property
    def liveness_floor(self) -> float:
        return self.liveness_floor_pct / 100
