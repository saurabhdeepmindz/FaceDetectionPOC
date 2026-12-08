"""
@file     libs/pipeline/ports/image_figures_port.py
@module   Device API: enrolment
@description
  The port that measures a picture: faces, sharpness, brightness.
  In plain words: `measure(image)` gives the figures the enrolment gate judges; the real measuring (OpenCV and a face detector) is a later card.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/ports/image_figures_port.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-14
"""
from dataclasses import dataclass, field
from typing import Protocol

from libs.ml_runtime import DecodedImage


@dataclass(frozen=True)
class FaceFigure:
    """One face in a picture: height as percent of the picture height and in pixels, how far its centre is from the picture centre (percent), head angles in degrees."""

    height_pct: float
    height_px: float
    center_offset_pct: float
    yaw: float = 0.0
    pitch: float = 0.0
    roll: float = 0.0


@dataclass(frozen=True)
class ImageFigures:
    """Everything the gate needs from one picture: its faces (any order), the sharpness number and the brightness (0 to 255)."""

    faces: tuple[FaceFigure, ...] = field(default_factory=tuple)
    sharpness: float = 0.0
    brightness: float = 0.0


class ImageFiguresPort(Protocol):
    """
    @class ImageFiguresPort
    @story US-API01-002
    @subtask ST-API01-002-BE-14
    In plain words: `measure(image)` returns `ImageFigures`; a picture that cannot be measured raises, it is never guessed.
    @dependencies DecodedImage
    Class RTM: US-API01-002 | ST-API01-002-BE-14 | no contract
    """

    def measure(self, image: DecodedImage) -> ImageFigures: ...
