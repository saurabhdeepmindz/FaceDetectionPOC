"""
@file     config/liveness.py
@module   Device API: live person settings
@description
  Every threshold of the live-person check as a typed setting (rule thresholds, challenge life, infrared limits, frame counts).
  In plain words: a caller can never change one; the values are the proof-of-concept defaults, calibrated later on the customer's pictures.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/config/liveness.py
@lld-synced v0.1
@status   built
@story    US-API03-003
@subtask  ST-API03-003-BE-03
"""

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class LivenessSettings(BaseSettings):
    """
    @class LivenessSettings
    @story US-API03-003
    @subtask ST-API03-003-BE-03
    In plain words: read from the environment (prefix FDAPI_LIVENESS_) with safe defaults; a value out of range stops start-up.
    @dependencies pydantic-settings
    Class RTM: US-API03-003 | ST-API03-003-BE-03 | no contract
    """

    model_config = SettingsConfigDict(env_prefix="FDAPI_LIVENESS_", env_file=None, extra="ignore", case_sensitive=False, frozen=True)

    frames_min: int = Field(default=2, ge=1, le=10)
    frames_max: int = Field(default=5, ge=1, le=10)
    challenge_life_seconds: int = Field(default=45, ge=5, le=300)
    # rule 1: frozen or duplicated frames
    rule1_min_face_change: float = Field(default=0.45, ge=0.0, le=1.0)
    # rule 2: appearance
    rule2_mean_min: float = Field(default=0.58, ge=0.0, le=1.0)
    rule2_photo_min: float = Field(default=0.42, ge=0.0, le=1.0)
    rule2_real_share_min: float = Field(default=0.5, ge=0.0, le=1.0)
    # rule 3: flat rigid motion
    rule3_rigidity_min: float = Field(default=0.88, ge=0.0, le=1.0)
    rule3_flow_min: float = Field(default=1.2, ge=0.0, le=100.0)
    rule3_mean_max: float = Field(default=0.85, ge=0.0, le=1.0)
    # rule 4: borderline and still
    rule4_score_low: float = Field(default=0.58, ge=0.0, le=1.0)
    rule4_score_high: float = Field(default=0.78, ge=0.0, le=1.0)
    rule4_landmark_max: float = Field(default=0.0022, ge=0.0, le=1.0)
    rule4_glare_min: float = Field(default=0.08, ge=0.0, le=1.0)
    # rule 5: screen glare
    rule5_mean_max: float = Field(default=0.72, ge=0.0, le=1.0)
    rule5_glare_min: float = Field(default=0.14, ge=0.0, le=1.0)
    # single photo and infrared
    single_pass_min: float = Field(default=0.58, ge=0.0, le=1.0)
    ir_contrast_min: float = Field(default=14.0, ge=0.0, le=255.0)
    ir_brightness_min: float = Field(default=20.0, ge=0.0, le=255.0)
    ir_brightness_max: float = Field(default=245.0, ge=0.0, le=255.0)
    # repeated spoof refusals from one key
    spoof_alert_threshold: int = Field(default=5, ge=1, le=1000)
    spoof_alert_window_seconds: int = Field(default=60, ge=10, le=3600)

    @model_validator(mode="after")
    def _ranges_make_sense(self) -> "LivenessSettings":
        if self.frames_min > self.frames_max or self.rule4_score_low > self.rule4_score_high or self.ir_brightness_min >= self.ir_brightness_max:
            raise ValueError("a range in the live-person settings is the wrong way round")
        return self
