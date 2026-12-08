"""
@file     libs/ml_runtime/ports/burst_signals_port.py
@module   Device API: live person
@description
  The port that measures the movement and glare signals of a burst of photos.
  In plain words: the signals the decision rules read; no photo leaves.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-03/pseudo-code/libs/ml_runtime/ports/burst_signals_port.py
@lld-synced v0.1
@status   built
@story    US-API03-002
@subtask  ST-API03-002-BE-02
"""

from dataclasses import dataclass
from typing import Protocol

from libs.ml_runtime.ports.image_decoder_port import DecodedImage


@dataclass(frozen=True)
class BurstSignals:
    """The measured signals of a burst: the largest pixel change inside the face, the rigidity and speed of the face flow, the landmark movement and the glare."""

    face_change: float
    rigidity: float
    flow_speed: float
    landmark_motion: float
    glare: float


class BurstSignalsPort(Protocol):
    """
    @class BurstSignalsPort
    @story US-API03-002
    @subtask ST-API03-002-BE-02
    In plain words: `burst_signals(images)` returns the `BurstSignals` of 2 to 5 decoded photos.
    @dependencies DecodedImage, BurstSignals
    Class RTM: US-API03-002 | ST-API03-002-BE-02 | no contract
    """

    def burst_signals(self, images: list[DecodedImage]) -> BurstSignals: ...
