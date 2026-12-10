"""
@file     libs/ml_runtime/services/solvepnp_head_pose_service.py
@module   Device API: presence gate
@description
  Estimates the head angles in 3D from the five face landmarks (OpenCV solvePnP against a fixed average face).
  In plain words: it fits a standard 3D face to the five points the detector found and reads yaw, pitch and roll from the fit; if the fit fails it uses the landmark estimate.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.2.md
@pseudo-source none (R103)
@lld-synced v0.2
@status   built
@story    US-API04-008
@subtask  ST-API04-008-BE-01
@contract C-API04-01
"""
import math
from typing import Any

from libs.ml_runtime.ports.face_detector_port import DetectedFace
from libs.ml_runtime.ports.head_pose_port import HeadPose, HeadPosePort
from libs.ml_runtime.ports.image_decoder_port import DecodedImage

# An average adult face in millimetres: x to the right, y down, z away from the camera. Order: nose tip, image-left eye, image-right eye,
# image-left mouth corner, image-right mouth corner.
MODEL_POINTS = ((0.0, 0.0, 0.0), (-32.0, -34.0, 35.0), (32.0, -34.0, 35.0), (-26.0, 38.0, 25.0), (26.0, 38.0, 25.0))
AVERAGE_EYE_DISTANCE_MM = 64.0
MAX_ANGLE = 90.0


class SolvePnpHeadPoseService:
    """
    @class SolvePnpHeadPoseService
    @story US-API04-008
    @subtask ST-API04-008-BE-01
    @contract C-API04-01
    In plain words: `estimate(image, face)` returns yaw (positive when the nose points to the right of the picture), pitch (positive when the nose points
    down) and roll (positive when the right-hand eye is lower), in degrees. It satisfies `HeadPosePort`. A face without five landmarks, a failed fit or a
    missing OpenCV gives the answer of the fallback (the landmark estimate), so a check never stops because of the pose.
    @dependencies HeadPosePort (the fallback), opencv and numpy (loaded on first use)
    Class RTM: US-API04-008 | ST-API04-008-BE-01 | C-API04-01
    """

    def __init__(self, fallback: HeadPosePort, cv2_module: Any = None) -> None:
        self._fallback, self._cv2 = fallback, cv2_module

    def estimate(self, image: DecodedImage, face: DetectedFace) -> HeadPose:
        """
        @method SolvePnpHeadPoseService.estimate
        @story US-API04-008
        """
        if len(face.landmarks) != 5:
            return self._fallback.estimate(image, face)
        try:
            fitted = self._fit(image, face)
        except (ImportError, ArithmeticError, ValueError):
            fitted = None
        return fitted if fitted is not None else self._fallback.estimate(image, face)

    def _fit(self, image: DecodedImage, face: DetectedFace) -> HeadPose | None:
        """The solvePnP fit; None when OpenCV says no or the answer is not a number."""
        import numpy

        cv2 = self._cv2
        if cv2 is None:
            import cv2  # noqa: PLC0415
        (lx, ly), (rx, ry), (nx, ny), (mlx, mly), (mrx, mry) = face.landmarks
        eye_px = math.hypot(rx - lx, ry - ly)
        if eye_px <= 0.0:
            return None
        points = numpy.array([(nx, ny), (lx, ly), (rx, ry), (mlx, mly), (mrx, mry)], dtype=numpy.float64)
        focal = float(max(image.width, image.height))
        camera = numpy.array([[focal, 0.0, image.width / 2.0], [0.0, focal, image.height / 2.0], [0.0, 0.0, 1.0]], dtype=numpy.float64)
        start = numpy.array([[0.0], [0.0], [focal * AVERAGE_EYE_DISTANCE_MM / eye_px]], dtype=numpy.float64)
        found, rotation_vector, _ = cv2.solvePnP(numpy.array(MODEL_POINTS, dtype=numpy.float64), points, camera, numpy.zeros((4, 1)),
                                                 rvec=numpy.zeros((3, 1)), tvec=start, useExtrinsicGuess=True, flags=cv2.SOLVEPNP_ITERATIVE)
        if not found:
            return None
        matrix, _ = cv2.Rodrigues(rotation_vector)
        nose, side = -matrix[:, 2], matrix[:, 0]  # where the nose points, and where the face's own x axis points
        yaw = math.degrees(math.atan2(nose[0], -nose[2]))
        pitch = math.degrees(math.atan2(nose[1], math.hypot(nose[0], nose[2])))
        roll = math.degrees(math.atan2(side[1], side[0]))
        if not all(math.isfinite(v) for v in (yaw, pitch, roll)):
            return None
        clip = lambda v: round(max(-MAX_ANGLE, min(MAX_ANGLE, v)), 1)  # noqa: E731
        return HeadPose(clip(yaw), clip(pitch), clip(roll))
