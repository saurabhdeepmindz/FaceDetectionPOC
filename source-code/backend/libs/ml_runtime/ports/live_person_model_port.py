"""
@file     libs/ml_runtime/ports/live_person_model_port.py
@module   Device API: live person
@description
  The port of the two live-person models: scores one photo.
  In plain words: each photo gets a real score and a real or spoof label.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/ml_runtime/ports/live_person_model_port.py
@lld-synced v0.1
@status   built
@story    US-API03-002
@subtask  ST-API03-002-BE-01
"""

from dataclasses import dataclass
from typing import Protocol

from libs.ml_runtime.ports.image_decoder_port import DecodedImage


@dataclass(frozen=True)
class ModelScore:
    """The combined score of the two models for one photo: 0.0 (spoof) to 1.0 (real), whether it is labelled real, and whether the photo was brightened first (dim face)."""

    real_score: float
    labelled_real: bool
    low_light: bool = False  # R104: the face was dim and was brightened before it was scored


class LivePersonModelPort(Protocol):
    """
    @class LivePersonModelPort
    @story US-API03-002
    @subtask ST-API03-002-BE-01
    In plain words: `score(image)` scores one photo with both models.
    @dependencies DecodedImage, ModelScore
    Class RTM: US-API03-002 | ST-API03-002-BE-01 | no contract
    """

    def score(self, image: DecodedImage) -> ModelScore: ...
