"""
@file     config/models.py
@module   Platform security
@description
  ModelSettings: the model file, its version and the picture size limit.
  In plain words: environment prefix FDAPI_MODEL_; frozen; the model file is checked against the manifest before it is loaded.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/config/models.py
@lld-synced v0.1
@status   built
@story    US-API01-004
@subtask  ST-API01-004-BE-05
"""
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class ModelSettings(BaseSettings):
    """
    @class ModelSettings
    @story US-API01-004
    @subtask ST-API01-004-BE-05
    In plain words: where the face model file is (`embedder_path`, empty means not installed and the call fails closed), the version
    written with every saved face, and the longest side a decoded picture may keep.
    @dependencies pydantic-settings
    Class RTM: US-API01-004 | ST-API01-004-BE-05 | no contract
    """

    model_config = SettingsConfigDict(env_prefix="FDAPI_MODEL_", env_file=None, extra="ignore", case_sensitive=False, frozen=True)

    model_dir: str = Field(default="models", min_length=1, max_length=500)  # the folder with the model files and models.manifest.json (env FDAPI_MODEL_MODEL_DIR)
    embedder_path: str | None = Field(default=None, max_length=500)
    embedder_version: str = Field(default="auraface-v1-r100-512d", min_length=1, max_length=64)
    max_image_side: int = Field(default=1280, ge=64, le=4096)
    head_pose_method: Literal["pnp", "landmarks"] = "pnp"  # pnp = 3D fit (R103); landmarks = the simple estimate of R78; a failed fit falls back to it either way
