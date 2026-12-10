"""
@file     libs/ml_runtime/services/landmark_head_pose_service.py
@module   Device API: presence gate
@description
  Estimates the head angles from the five face landmarks (no model).
  In plain words: roll from the line between the eyes; yaw from how far the nose sits from the middle of the eyes; pitch from where the nose sits between eyes and mouth.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R78)
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-14
"""
import math

from libs.ml_runtime.ports.face_detector_port import DetectedFace
from libs.ml_runtime.ports.head_pose_port import HeadPose
from libs.ml_runtime.ports.image_decoder_port import DecodedImage

NEUTRAL_NOSE_RATIO = 0.55  # the nose sits about 55 percent of the way from the eyes down to the mouth on a face looking straight ahead
PITCH_DEGREES_PER_UNIT = 90.0


class LandmarkHeadPoseService:
    """
    @class LandmarkHeadPoseService
    @story US-API04-001
    @subtask ST-API04-001-BE-14
    In plain words: `estimate(image, face)` gives yaw, pitch and roll in degrees from the landmarks; a face without landmarks gives 0, 0, 0 (the
    gate then judges size, position, sharpness and light only). These are working figures from geometry, not a pose model; calibration on ABC
    pictures is an open item of EPIC-API-04.
    @dependencies none
    Class RTM: US-API04-001 | ST-API04-001-BE-14 | no contract
    """

    def estimate(self, image: DecodedImage, face: DetectedFace) -> HeadPose:
        """
        @method LandmarkHeadPoseService.estimate
        @story US-API04-001
        """
        if len(face.landmarks) != 5:
            return HeadPose(0.0, 0.0, 0.0)
        (lx, ly), (rx, ry), (nx, ny), (mlx, mly), (mrx, mry) = face.landmarks
        eye_distance = math.hypot(rx - lx, ry - ly)
        if eye_distance <= 0.0:
            return HeadPose(0.0, 0.0, 0.0)
        roll = math.degrees(math.atan2(ry - ly, rx - lx))
        eyes_x, eyes_y = (lx + rx) / 2, (ly + ry) / 2
        mouth_y = (mly + mry) / 2
        yaw = math.degrees(math.asin(max(-1.0, min(1.0, 2 * (nx - eyes_x) / (1.6 * eye_distance)))))
        span = mouth_y - eyes_y
        pitch = 0.0 if span <= 0 else ((ny - eyes_y) / span - NEUTRAL_NOSE_RATIO) * PITCH_DEGREES_PER_UNIT
        return HeadPose(round(yaw, 1), round(pitch, 1), round(roll, 1))
