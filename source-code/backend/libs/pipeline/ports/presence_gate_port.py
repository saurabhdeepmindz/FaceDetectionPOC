"""
@file     libs/pipeline/ports/presence_gate_port.py
@module   Device API: capture stage
@description
  The port of the photo-quality gate, with its profile (limits) and verdict (first failing code, or the best photo and the figures).
  In plain words: the gate is a separate piece (EPIC-API-04); the capture stage only asks it and reads the verdict.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/ports/presence_gate_port.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-06
"""

from dataclasses import dataclass, field
from typing import Protocol

from libs.ml_runtime import DecodedImage


@dataclass(frozen=True)
class GateProfile:
    """The limits of one use of the gate (the enrolment profile is stricter than a check)."""

    min_face_height_pct: float
    min_face_height_px: int
    min_sharpness: float
    min_brightness: float
    max_brightness: float
    max_second_face_pct: float
    max_center_offset_pct: float
    max_yaw: float
    max_pitch: float
    max_roll: float


@dataclass(frozen=True)
class GateVerdict:
    """
    The result of the gate. `code`, `message` and `hint` are set when the photos fail; `best_index` and `figures` when they pass.
    `best()` is the index of the best photo.
    """

    passed: bool
    code: str | None = None
    message: str | None = None
    hint: str | None = None
    best_index: int = 0
    figures: dict = field(default_factory=dict)

    def best(self) -> int:
        return self.best_index


class PresenceGatePort(Protocol):
    """
    @class PresenceGatePort
    @story US-API01-002
    @subtask ST-API01-002-BE-06
    In plain words: `assess(images, profile)` returns a `GateVerdict`; it never raises for a bad photo, it says why in the verdict.
    @dependencies GateProfile, GateVerdict
    Class RTM: US-API01-002 | ST-API01-002-BE-06 | no contract
    """

    def assess(self, images: list[DecodedImage], profile: GateProfile) -> GateVerdict: ...
