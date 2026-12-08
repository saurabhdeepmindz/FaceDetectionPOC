"""
@file     libs/ml_runtime/ports/head_pose_port.py
@module   Device API: presence gate
@description
  Port of the head-pose estimator.
  In plain words: `estimate(image, face)` gives yaw, pitch and roll in degrees.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/ml_runtime/ports/head_pose_port.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-14
@contract C-API04-01
"""

from dataclasses import dataclass
from typing import Protocol

from libs.ml_runtime.ports.face_detector_port import DetectedFace
from libs.ml_runtime.ports.image_decoder_port import DecodedImage


@dataclass(frozen=True)
class HeadPose:
    """Head angles in degrees."""

    yaw: float
    pitch: float
    roll: float


class HeadPosePort(Protocol):
    """
    @class HeadPosePort
    @story US-API04-001
    @subtask ST-API04-001-BE-14
    @contract C-API04-01
    In plain words: `estimate(image, face)` returns the `HeadPose` of one detected face. A failing model raises.
    @dependencies DecodedImage, DetectedFace
    Class RTM: US-API04-001 | ST-API04-001-BE-14 | C-API04-01
    """

    def estimate(self, image: DecodedImage, face: DetectedFace) -> HeadPose: ...
