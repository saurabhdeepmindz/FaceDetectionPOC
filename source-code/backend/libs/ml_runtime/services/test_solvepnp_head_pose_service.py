"""
@file     libs/ml_runtime/services/test_solvepnp_head_pose_service.py
@module   Device API: presence gate
@description
  Tests of the 3D head-pose service: angles recovered from landmarks made by projecting a known head, the sign rules and every fallback.
  In plain words: a head turned by a known angle is drawn as five points, and the service must read the angle back.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.2.md
@pseudo-source none (R103)
@lld-synced v0.2
@status   built
@story    US-API04-008
@subtask  ST-API04-008-BE-02
"""
import math

import numpy
import pytest

from libs.ml_runtime import DecodedImage, DetectedFace, HeadPose, LandmarkHeadPoseService, SolvePnpHeadPoseService
from libs.ml_runtime.services.solvepnp_head_pose_service import MODEL_POINTS

WIDTH, HEIGHT, DEPTH = 640, 480, 600.0
PIC = DecodedImage(WIDTH, HEIGHT, numpy.zeros((HEIGHT, WIDTH, 3), dtype=numpy.uint8))


def head(yaw: float = 0.0, pitch: float = 0.0, roll: float = 0.0) -> DetectedFace:
    """Five landmarks of a head turned by the given angles, as the detector lists them: eye, eye, nose, mouth, mouth (image order)."""
    y, p, r = (math.radians(v) for v in (yaw, pitch, roll))
    ry = numpy.array([[math.cos(-y), 0, math.sin(-y)], [0, 1, 0], [-math.sin(-y), 0, math.cos(-y)]])
    rx = numpy.array([[1, 0, 0], [0, math.cos(p), -math.sin(p)], [0, math.sin(p), math.cos(p)]])
    rz = numpy.array([[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1]])
    moved = (rz @ rx @ ry @ numpy.array(MODEL_POINTS).T).T + numpy.array([0, 0, DEPTH])
    focal = max(WIDTH, HEIGHT)
    uv = [(focal * x / z + WIDTH / 2, focal * yy / z + HEIGHT / 2) for x, yy, z in moved]
    nose, left_eye, right_eye, left_mouth, right_mouth = uv
    return DetectedFace(250, 150, 140, 170, 0.95, (left_eye, right_eye, nose, left_mouth, right_mouth))


def service() -> SolvePnpHeadPoseService:
    return SolvePnpHeadPoseService(LandmarkHeadPoseService())


class TestSolvePnpHeadPoseService:
    def test_a_face_looking_straight_ahead_is_near_zero(self):
        """@tc TC-API04-008-P01"""
        pose = service().estimate(PIC, head())
        assert abs(pose.yaw) < 1.5 and abs(pose.pitch) < 1.5 and abs(pose.roll) < 1.5

    @pytest.mark.parametrize("yaw", [-30.0, -15.0, 10.0, 22.0, 35.0])
    def test_the_turn_of_the_head_is_read_back(self, yaw):
        """@tc TC-API04-008-P02"""
        assert abs(service().estimate(PIC, head(yaw=yaw)).yaw - yaw) < 2.0

    def test_pitch_and_roll_are_read_back(self):
        """@tc TC-API04-008-P03"""
        pose = service().estimate(PIC, head(pitch=15.0, roll=12.0))
        assert abs(pose.pitch - 15.0) < 2.5 and abs(pose.roll - 12.0) < 2.5

    def test_nose_to_the_right_is_positive_like_the_landmark_estimate(self):
        """@tc TC-API04-008-P04"""
        face = head(yaw=20.0)
        assert service().estimate(PIC, face).yaw > 10 and LandmarkHeadPoseService().estimate(PIC, face).yaw > 10
        assert service().estimate(PIC, head(yaw=-20.0)).yaw < -10

    def test_noise_of_half_a_pixel_moves_the_angle_by_a_few_degrees_at_most(self):
        """@tc TC-API04-008-P05"""
        rng = numpy.random.default_rng(7)
        face = head(yaw=15.0)
        noisy = DetectedFace(face.x, face.y, face.width, face.height, face.confidence, tuple((x + float(rng.normal(0, 0.5)), y + float(rng.normal(0, 0.5))) for x, y in face.landmarks))
        assert abs(service().estimate(PIC, noisy).yaw - 15.0) < 4.0

    def test_a_face_without_five_landmarks_gives_the_fallback_answer(self):
        """@tc TC-API04-008-P06"""
        bare = DetectedFace(250, 150, 140, 170, 0.9)
        assert service().estimate(PIC, bare) == HeadPose(0.0, 0.0, 0.0)

    def test_a_failed_fit_gives_the_fallback_answer(self):
        """@tc TC-API04-008-P07"""
        class NoFit:
            SOLVEPNP_ITERATIVE = 0

            @staticmethod
            def solvePnP(*args, **kwargs):  # noqa: N802
                return False, None, None

        face = head(yaw=20.0)
        assert SolvePnpHeadPoseService(LandmarkHeadPoseService(), NoFit()).estimate(PIC, face) == LandmarkHeadPoseService().estimate(PIC, face)

    def test_a_missing_opencv_gives_the_fallback_answer(self):
        """@tc TC-API04-008-P08"""
        class Broken:
            SOLVEPNP_ITERATIVE = 0

            @staticmethod
            def solvePnP(*args, **kwargs):  # noqa: N802
                raise ValueError("bad points")

        face = head(yaw=-18.0)
        assert SolvePnpHeadPoseService(LandmarkHeadPoseService(), Broken()).estimate(PIC, face) == LandmarkHeadPoseService().estimate(PIC, face)

    def test_eyes_on_one_point_never_raise(self):
        """@tc TC-API04-008-S01"""
        same = ((100.0, 100.0), (100.0, 100.0), (100.0, 120.0), (95.0, 140.0), (105.0, 140.0))
        pose = service().estimate(PIC, DetectedFace(80, 80, 60, 80, 0.9, same))
        assert isinstance(pose, HeadPose)

    def test_angles_are_held_to_ninety_degrees(self):
        """@tc TC-API04-008-S02"""
        pose = service().estimate(PIC, head(yaw=35.0, pitch=-20.0, roll=25.0))
        assert all(-90.0 <= v <= 90.0 for v in (pose.yaw, pose.pitch, pose.roll))
