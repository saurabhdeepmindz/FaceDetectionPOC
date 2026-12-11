"""
@file     config/recognition.py
@module   Device API: recognition
@description
  RecognitionSettings: the decision and search values of verify and identify.
  In plain words: environment prefix FDAPI_RECOGNITION_; frozen; the default match threshold, the platform floor, how many candidates, and when the index is used.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-02/pseudo-code/config/recognition.py
@lld-synced v0.1
@status   built
@story    US-API02-006
@subtask  ST-API02-006-BE-01
"""
from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class RecognitionSettings(BaseSettings):
    """
    @class RecognitionSettings
    @story US-API02-006
    @subtask ST-API02-006-BE-01
    In plain words: `default_threshold` 0.42 (cosine similarity, higher is stricter) is used when neither the site nor the request names one;
    `platform_min_threshold` 0.30 is the lowest any tenant may be set to and the floor under a caller's own value; identify returns `top_k_default`
    3 candidates (1 to `top_k_limit` 10); a group below `exact_scan_limit` 5,000 faces is searched exactly, a bigger one with the index at `ef_search` 80.
    @dependencies pydantic-settings
    Class RTM: US-API02-006 | ST-API02-006-BE-01 | no contract
    """

    model_config = SettingsConfigDict(env_prefix="FDAPI_RECOGNITION_", env_file=None, extra="ignore", case_sensitive=False, frozen=True)

    default_threshold: float = Field(default=0.42, gt=0.0, lt=1.0)
    platform_min_threshold: float = Field(default=0.30, gt=0.0, lt=1.0)
    top_k_default: int = Field(default=3, ge=1, le=50)
    top_k_limit: int = Field(default=10, ge=1, le=50)
    ef_search: int = Field(default=80, ge=10, le=1000)
    exact_scan_limit: int = Field(default=5000, ge=1, le=1_000_000)
    pool_start: int = Field(default=50, ge=10, le=20_000)  # index search: nearest faces of the tenant read first, then the group and active checks
    pool_limit: int = Field(default=20_000, ge=10, le=100_000)  # the pool grows 4 times at a time up to this, then the exact query is used
    duplicate_check_enabled: bool = True  # R105: enrolment refuses a face that already belongs to another active employee of the tenant
    multi_face_enabled: bool = False  # R112: POST /v1/faces/identify-multi answers only when the platform owner has switched it on (a group photo is a different use of the service)
    multi_face_max: int = Field(default=8, ge=1, le=20)  # faces checked in one photo; the biggest come first, the rest are counted and not checked
    multi_face_margin: float = Field(default=0.3, ge=0.0, le=1.0)  # share of the face box added on every side before the face is checked on its own
    ambiguous_margin: float = Field(default=0.04, ge=0.0, le=0.3)  # R108: a match whose runner-up is within this similarity is flagged ambiguous (0 switches the flag off)
    photos_per_check: int = Field(default=1, ge=1, le=5)  # R124: the fewest photos a check (verify, identify) must hold; ABC's terminal sends one, 1 means any number from 1 to 5 is accepted
    duplicate_threshold: float = Field(default=0.52, gt=0.0, lt=1.0)  # cosine similarity at or above which two faces count as one person

    @model_validator(mode="after")
    def _ordered(self) -> "RecognitionSettings":
        if self.platform_min_threshold > self.default_threshold:
            raise ValueError("the platform minimum cannot be above the default threshold")
        if self.duplicate_threshold < self.default_threshold:
            raise ValueError("the duplicate threshold cannot be below the default match threshold")
        if self.top_k_default > self.top_k_limit:
            raise ValueError("the default candidate count cannot be above the limit")
        return self
