"""
@file     config/enrolment.py
@module   Platform security
@description
  The enrolment gate profile, field limits and same-ID scope as typed settings.
  In plain words: defaults equal the owner-confirmed enrolment limits (CD-06); a bad value stops start-up.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/config/enrolment.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-08
"""

from typing import Literal

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class EnrolmentSettings(BaseSettings):
    """
    @class EnrolmentSettings
    @story US-API01-002
    @subtask ST-API01-002-BE-08
    In plain words: environment prefix FDAPI_ENROL_; frozen. Gate profile (height 20 percent and 80 pixels, sharpness 45, brightness 38 to 225, second face under 20 percent,
    centre 25 percent, yaw 25, pitch 20, roll 20), field limits (metadata 20 keys, 200 characters, 4000 bytes) and the scope of the same-ID rule (group).
    @dependencies pydantic-settings
    Class RTM: US-API01-002 | ST-API01-002-BE-08 | no contract
    """

    model_config = SettingsConfigDict(env_prefix="FDAPI_ENROL_", env_file=None, extra="ignore", case_sensitive=False, frozen=True)

    min_face_height_pct: float = Field(default=20.0, ge=5.0, le=90.0)
    min_face_height_px: int = Field(default=80, ge=20, le=2000)
    min_sharpness: float = Field(default=45.0, ge=0.0, le=1000.0)
    min_brightness: float = Field(default=38.0, ge=0.0, le=255.0)
    max_brightness: float = Field(default=225.0, ge=0.0, le=255.0)
    max_second_face_pct: float = Field(default=20.0, ge=0.0, le=100.0)
    max_center_offset_pct: float = Field(default=25.0, ge=5.0, le=100.0)
    max_yaw: float = Field(default=25.0, ge=5.0, le=90.0)
    max_pitch: float = Field(default=20.0, ge=5.0, le=90.0)
    max_roll: float = Field(default=20.0, ge=5.0, le=90.0)
    metadata_max_keys: int = Field(default=20, ge=0, le=100)
    metadata_max_chars: int = Field(default=200, ge=1, le=2000)
    metadata_max_bytes: int = Field(default=4000, ge=1, le=100000)
    same_id_scope: Literal["group", "tenant"] = "group"

    @model_validator(mode="after")
    def brightness_range_is_ordered(self) -> "EnrolmentSettings":
        if self.min_brightness >= self.max_brightness:
            raise ValueError("min_brightness must be below max_brightness")
        return self
