"""
@file     libs/ml_runtime/ports/face_detector_port.py
@module   Device API: presence gate
@description
  Port of the face detector.
  In plain words: `detect(image)` lists the faces with a box and a confidence.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/ml_runtime/ports/face_detector_port.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-14
@contract C-API04-01
"""

from dataclasses import dataclass
from typing import Protocol

from libs.ml_runtime.ports.image_decoder_port import DecodedImage


@dataclass(frozen=True)
class DetectedFace:
    """A box in pixels (left, top, width, height), the detector's confidence from 0 to 1 and, when the detector gives them, the five landmarks (x, y) in the order
    left eye (as seen in the picture), right eye, nose tip, left mouth corner, right mouth corner."""

    x: float
    y: float
    width: float
    height: float
    confidence: float
    landmarks: tuple[tuple[float, float], ...] = ()


class FaceDetectorPort(Protocol):
    """
    @class FaceDetectorPort
    @story US-API04-001
    @subtask ST-API04-001-BE-14
    @contract C-API04-01
    In plain words: `detect(image)` returns the `DetectedFace` list, possibly empty. A failing model raises; the gate turns that into 503.
    @dependencies DecodedImage
    Class RTM: US-API04-001 | ST-API04-001-BE-14 | C-API04-01
    """

    def detect(self, image: DecodedImage) -> list[DetectedFace]: ...
