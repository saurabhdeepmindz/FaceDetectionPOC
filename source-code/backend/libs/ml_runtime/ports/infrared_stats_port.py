"""
@file     libs/ml_runtime/ports/infrared_stats_port.py
@module   Device API: live person
@description
  The port that measures an infrared image: contrast, mean brightness and whether a live face is in it.
  In plain words: the numbers the infrared hook reads; no photo leaves.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/ml_runtime/ports/infrared_stats_port.py
@lld-synced v0.1
@status   built
@story    US-API03-005
@subtask  ST-API03-005-BE-01
"""

from dataclasses import dataclass
from typing import Protocol

from libs.ml_runtime.ports.image_decoder_port import DecodedImage


@dataclass(frozen=True)
class InfraredStats:
    """The measured statistics of an infrared image."""

    contrast: float
    brightness: float
    face_found: bool


class InfraredStatsPort(Protocol):
    """
    @class InfraredStatsPort
    @story US-API03-005
    @subtask ST-API03-005-BE-01
    In plain words: `infrared_stats(image)` returns the `InfraredStats` of one infrared image.
    @dependencies DecodedImage, InfraredStats
    Class RTM: US-API03-005 | ST-API03-005-BE-01 | no contract
    """

    def infrared_stats(self, image: DecodedImage) -> InfraredStats: ...
