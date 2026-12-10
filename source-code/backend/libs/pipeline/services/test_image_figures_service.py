"""
@file     libs/pipeline/services/test_image_figures_service.py
@module   Device API: presence gate
@description
  Tests of the picture measurement for the gate (faces, sharpness, brightness).
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R78)
@lld-synced v0.1
@status   built
@story    US-API01-002, US-API04-001
@subtask  ST-API01-002-BE-14
"""
import numpy

from libs.ml_runtime import DecodedImage, DetectedFace, HeadPose, OpenCvPictureStatsService
from libs.pipeline import ImageFiguresService, ProfileGateService
from libs.pipeline.policies.gate_profile_policy import GateProfilePolicy


class Detector:
    def __init__(self, faces):
        self.faces = faces

    def detect(self, image):
        return self.faces


class Pose:
    def estimate(self, image, face):
        return HeadPose(3.0, -2.0, 1.0)


def noisy(height=200, width=300, level=120):
    rng = numpy.random.default_rng(1)
    return DecodedImage(width, height, numpy.clip(rng.normal(level, 40, (height, width, 3)), 0, 255).astype(numpy.uint8))


class TestImageFiguresService:
    def test_a_centred_face_gives_its_size_position_angles_and_the_picture_figures(self):
        """@tc TC-API01-002-P20"""
        figures = ImageFiguresService(Detector([DetectedFace(110, 50, 80, 100, 0.9)]), Pose(), OpenCvPictureStatsService()).measure(noisy())
        face = figures.faces[0]
        assert face.height_pct == 50.0 and face.height_px == 100.0 and face.center_offset_pct == 0.0
        assert (face.yaw, face.pitch, face.roll) == (3.0, -2.0, 1.0)
        assert figures.sharpness > 45 and 100 < figures.brightness < 140

    def test_the_gate_passes_a_good_picture_and_says_no_face_for_an_empty_one(self):
        """@tc TC-API01-002-P21"""
        profile = GateProfilePolicy().enrol_profile()
        good = ProfileGateService(ImageFiguresService(Detector([DetectedFace(110, 50, 80, 100, 0.9)]), Pose(), OpenCvPictureStatsService())).assess([noisy()], profile)
        assert good.passed and good.figures["faces_found"] == 1
        empty = ProfileGateService(ImageFiguresService(Detector([]), Pose(), OpenCvPictureStatsService())).assess([noisy()], profile)
        assert not empty.passed and empty.code == "NO_FACE"

    def test_a_flat_dark_picture_is_refused_as_blurry_or_dark(self):
        """@tc TC-API01-002-S20"""
        flat = DecodedImage(300, 200, numpy.full((200, 300, 3), 10, dtype=numpy.uint8))
        verdict = ProfileGateService(ImageFiguresService(Detector([DetectedFace(110, 50, 80, 100, 0.9)]), Pose(), OpenCvPictureStatsService())).assess([flat], GateProfilePolicy().enrol_profile())
        assert not verdict.passed and verdict.code in {"TOO_BLURRY", "TOO_DARK"}
