"""
@file     libs/presence_gate/models/frame_faces_model.py
@module   Device API: presence gate
@description
  The faces found in one frame.
  In plain words: a frame size and its faces, each with a box, a confidence and head angles.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/models/frame_faces_model.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-02
@contract C-API04-01
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class FaceBox:
    """One detected face: left, top, width, height in pixels, detector confidence and head angles in degrees."""

    x: float
    y: float
    width: float
    height: float
    confidence: float = 1.0
    yaw: float = 0.0
    pitch: float = 0.0
    roll: float = 0.0

    @property
    def area(self) -> float:
        return self.width * self.height


@dataclass(frozen=True)
class FrameFaces:
    """
    @class FrameFaces
    @story US-API04-001
    @subtask ST-API04-001-BE-02
    @contract C-API04-01
    In plain words: `largest()` is the face of the biggest area (None when there is none); `count()` is the number of faces.
    @dependencies FaceBox
    Class RTM: US-API04-001 | ST-API04-001-BE-02 | C-API04-01
    """

    width: int
    height: int
    faces: tuple[FaceBox, ...] = ()

    def largest(self) -> FaceBox | None:
        """
        @method FrameFaces.largest
        @story US-API04-001
        """
        return max(self.faces, key=lambda face: face.area, default=None)

    def count(self) -> int:
        """
        @method FrameFaces.count
        @story US-API04-001
        """
        return len(self.faces)
