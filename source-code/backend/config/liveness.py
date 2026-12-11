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
    # R109: a held photo moves with its border; a screen photographed again shows a repeating pattern. Both rules refuse only a burst that is not clearly real (mean score under rule3_mean_max).
    rule6_ring_ratio_min: float = Field(default=0.9, ge=0.0, le=2.0)
    rule6_rigidity_min: float = Field(default=0.80, ge=0.0, le=1.0)
    rule6_flow_min: float = Field(default=1.2, ge=0.0, le=100.0)
    rule7_moire_min: float = Field(default=30.0, ge=1.0, le=10000.0)
    surround_rules_enabled: bool = True
    # R114: nose parallax (rule 8) and the flash-colour response (rule 9); both only refuse a score that is not clearly real (below rule3_mean_max)
    parallax_enabled: bool = True
    rule8_parallax_min: float = Field(default=0.03, ge=0.0, le=1.0)  # the nose's leftover movement, as a share of the eye distance, below which the face is flat
    parallax_min_motion: float = Field(default=0.15, ge=0.0, le=5.0)  # the face must move at least this much (share of the eye distance) between two photos for the test to mean anything
    flash_check_enabled: bool = True
    rule9_flash_response_min: float = Field(default=0.004, ge=0.0, le=1.0)  # the least tint toward the flash colours (share of colour) a real face shows
    # single photo and infrared
    single_pass_min: float = Field(default=0.58, ge=0.0, le=1.0)
    ir_contrast_min: float = Field(default=14.0, ge=0.0, le=255.0)
    ir_brightness_min: float = Field(default=20.0, ge=0.0, le=255.0)
    ir_brightness_max: float = Field(default=245.0, ge=0.0, le=255.0)
    # R104: dim face. The face is brightened before it is scored and the appearance limits (rule 2 and the single photo line) drop a little, never below a floor.
    low_light_enabled: bool = True
    low_light_face_brightness: float = Field(default=78.0, ge=20.0, le=150.0)  # mean grey level of the face box (0 to 255) under which a face counts as dim
    low_light_mean_relief: float = Field(default=0.07, ge=0.0, le=0.2)
    low_light_photo_relief: float = Field(default=0.06, ge=0.0, le=0.2)
    low_light_mean_floor: float = Field(default=0.45, ge=0.0, le=1.0)
    low_light_photo_floor: float = Field(default=0.30, ge=0.0, le=1.0)

    # R106: head-turn challenge. A borderline burst (not a clear spoof) is asked to turn the head once instead of being refused.
    head_turn_enabled: bool = True
    head_turn_life_seconds: int = Field(default=35, ge=5, le=300)
    head_turn_min_yaw_change: float = Field(default=9.0, ge=3.0, le=45.0)  # degrees of head turn, in the asked direction, between the first photo and the best one
    head_turn_floor: float = Field(default=0.36, ge=0.0, le=1.0)  # a burst whose mean score is under this is refused as a spoof, never offered the challenge
    head_turn_floor_dim: float = Field(default=0.26, ge=0.0, le=1.0)  # the same floor for a dim face
    head_turn_same_person_min: float = Field(default=0.30, ge=0.0, le=1.0)  # cosine similarity between the first and the turned photo of the one burst

    # repeated spoof refusals from one key
    spoof_alert_threshold: int = Field(default=5, ge=1, le=1000)
    spoof_alert_window_seconds: int = Field(default=60, ge=10, le=3600)

    @model_validator(mode="after")
    def _ranges_make_sense(self) -> "LivenessSettings":
        if self.frames_min > self.frames_max or self.rule4_score_low > self.rule4_score_high or self.ir_brightness_min >= self.ir_brightness_max:
            raise ValueError("a range in the live-person settings is the wrong way round")
        if self.head_turn_floor_dim > self.head_turn_floor:
            raise ValueError("the dim-face floor of the head-turn challenge cannot be above the normal floor")
        return self
