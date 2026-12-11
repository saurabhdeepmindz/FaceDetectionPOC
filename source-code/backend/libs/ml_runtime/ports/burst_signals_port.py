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
    ring_ratio: float = 0.0  # R109: movement just outside the face zone as a share of the movement inside it (a held photo moves with its border); 0 when the face does not move
    parallax: float = 0.0  # R114: the nose's movement left over after the eyes and mouth corners are fitted, as a share of the eye distance (a flat picture leaves almost none)
    parallax_measured: bool = False  # R114: False when a face or its landmarks were missing in a photo, or the face hardly moved
    flash_response: float = 0.0  # R114: the average tint of the face toward the colour shown on the screen for each photo (share of colour)
    flash_measured: bool = False  # R114: False unless the challenge asked for flash colours and there is one photo per colour
    moire: float = 0.0  # R109: strength of the sharpest repeating pattern in the face zone, as a multiple of the usual level at that frequency (a screen shows one)


class BurstSignalsPort(Protocol):
    """
    @class BurstSignalsPort
    @story US-API03-002
    @subtask ST-API03-002-BE-02
    In plain words: `burst_signals(images)` returns the `BurstSignals` of 2 to 5 decoded photos.
    @dependencies DecodedImage, BurstSignals
    Class RTM: US-API03-002 | ST-API03-002-BE-02 | no contract
    """

    def burst_signals(self, images: list[DecodedImage], flash: tuple[str, ...] | None = None) -> BurstSignals: ...
