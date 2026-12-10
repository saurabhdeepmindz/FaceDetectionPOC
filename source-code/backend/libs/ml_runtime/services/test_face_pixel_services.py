"""
@file     libs/ml_runtime/services/test_face_pixel_services.py
@module   Device API: presence gate
@description
  Tests of the face detector adapter, the head pose from landmarks, the aligned embedder and the face-crop live-person model (no model files needed).
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R78)
@lld-synced v0.1
@status   built
@story    US-API04-001, US-API01-004, US-API03-002
@subtask  ST-API04-001-BE-14
"""
import numpy
import pytest

from libs.common import InvalidRequestException, ServiceUnavailableException
from libs.ml_runtime import (
    AlignedFaceEmbedderService,
    DecodedImage,
    DetectedFace,
    FaceCropLivePersonService,
    FaceEmbedding,
    LandmarkHeadPoseService,
    YuNetFaceDetectorService,
)

PIC = DecodedImage(200, 100, numpy.zeros((100, 200, 3), dtype=numpy.uint8))
STRAIGHT = ((80.0, 40.0), (120.0, 40.0), (100.0, 55.0), (85.0, 70.0), (115.0, 70.0))


class FakeYuNet:
    def __init__(self, rows):
        self.rows, self.size = rows, None

    def setInputSize(self, size):  # noqa: N802
        self.size = size

    def detect(self, pixels):
        return 1, self.rows


class Face:
    def __init__(self, box=(70.0, 20.0, 60.0, 70.0), landmarks=STRAIGHT):
        self.box, self.landmarks = box, landmarks

    def detect(self, image):
        return [DetectedFace(*self.box, 0.9, self.landmarks)]


class Recorder:
    def __init__(self):
        self.seen = None

    def embed(self, image):
        self.seen = image
        return FaceEmbedding((1.0,), "m")


class TestYuNetFaceDetectorService:
    def test_rows_become_faces_best_first_with_landmarks(self):
        """@tc TC-API04-001-P20"""
        low = numpy.array([[10, 10, 20, 20, 12, 14, 18, 14, 15, 17, 12, 22, 18, 22, 0.75]], dtype=numpy.float32)
        high = numpy.array([[50, 20, 40, 50, 55, 30, 75, 30, 65, 40, 57, 55, 73, 55, 0.95]], dtype=numpy.float32)
        fake = FakeYuNet(numpy.vstack([low, high]))
        faces = YuNetFaceDetectorService(detector=fake).detect(PIC)
        assert [round(f.confidence, 2) for f in faces] == [0.95, 0.75] and len(faces[0].landmarks) == 5
        assert fake.size == (200, 100) and faces[0].landmarks[2] == (65.0, 40.0)

    def test_no_face_is_an_empty_list_and_a_bad_picture_is_refused(self):
        """@tc TC-API04-001-P21"""
        assert YuNetFaceDetectorService(detector=FakeYuNet(None)).detect(PIC) == []
        with pytest.raises(ValueError):
            YuNetFaceDetectorService(detector=FakeYuNet(None)).detect(DecodedImage(1, 1, numpy.zeros((1, 1), dtype=numpy.uint8)))

    def test_a_missing_model_file_fails_closed(self):
        """@tc TC-API04-001-S20"""
        with pytest.raises(ServiceUnavailableException):
            YuNetFaceDetectorService(model_path="no-such-file.onnx").detect(PIC)


class TestLandmarkHeadPoseService:
    def test_a_face_looking_straight_ahead_is_near_zero(self):
        """@tc TC-API04-001-P22"""
        pose = LandmarkHeadPoseService().estimate(PIC, DetectedFace(70, 20, 60, 70, 0.9, STRAIGHT))
        assert abs(pose.yaw) < 1 and abs(pose.roll) < 1 and abs(pose.pitch) < 10

    def test_nose_to_one_side_is_yaw_and_tilted_eyes_are_roll(self):
        """@tc TC-API04-001-P23"""
        turned = ((80.0, 40.0), (120.0, 40.0), (112.0, 55.0), (85.0, 70.0), (115.0, 70.0))
        tilted = ((80.0, 40.0), (120.0, 56.0), (100.0, 62.0), (85.0, 77.0), (115.0, 80.0))
        assert LandmarkHeadPoseService().estimate(PIC, DetectedFace(70, 20, 60, 70, 0.9, turned)).yaw > 15
        assert LandmarkHeadPoseService().estimate(PIC, DetectedFace(70, 20, 60, 70, 0.9, tilted)).roll > 15

    def test_no_landmarks_give_zero_angles(self):
        """@tc TC-API04-001-P24"""
        pose = LandmarkHeadPoseService().estimate(PIC, DetectedFace(70, 20, 60, 70, 0.9))
        assert (pose.yaw, pose.pitch, pose.roll) == (0.0, 0.0, 0.0)


class TestAlignedFaceEmbedderService:
    def test_the_recogniser_gets_a_112_crop_of_the_main_face(self):
        """@tc TC-API01-004-P20"""
        rec = Recorder()
        out = AlignedFaceEmbedderService(Face(), rec).embed(PIC)
        assert out.vector == (1.0,) and rec.seen.pixels.shape == (112, 112, 3)

    def test_no_face_is_an_invalid_request(self):
        """@tc TC-API01-004-S20"""
        class Empty:
            def detect(self, image):
                return []

        with pytest.raises(InvalidRequestException):
            AlignedFaceEmbedderService(Empty(), Recorder()).embed(PIC)


class FakeSession:
    def __init__(self, logits):
        self.logits, self.shape = logits, None

    def get_inputs(self):
        return [type("I", (), {"name": "in"})()]

    def run(self, names, feed):
        self.shape = feed["in"].shape
        return [numpy.array([self.logits])]


class TestFaceCropLivePersonService:
    def test_each_model_gets_an_80_crop_and_a_real_face_scores_high(self):
        """@tc TC-API03-002-P20"""
        a, b = FakeSession([0.1, 5.0, 0.1]), FakeSession([0.1, 4.0, 0.1])
        verdict = FaceCropLivePersonService(Face(), sessions=(a, b)).score(PIC)
        assert a.shape == (1, 3, 80, 80) and b.shape == (1, 3, 80, 80)
        assert verdict.labelled_real and verdict.real_score > 0.9

    def test_a_spoof_label_scores_low_and_no_face_is_never_live(self):
        """@tc TC-API03-002-S20"""
        spoof = FaceCropLivePersonService(Face(), sessions=(FakeSession([5.0, 0.1, 0.1]), FakeSession([5.0, 0.1, 0.1]))).score(PIC)
        assert not spoof.labelled_real and spoof.real_score < 0.1

        class Empty:
            def detect(self, image):
                return []

        none = FaceCropLivePersonService(Empty(), sessions=(FakeSession([0, 9, 0]), FakeSession([0, 9, 0]))).score(PIC)
        assert none.real_score == 0.0 and not none.labelled_real

    def test_a_missing_model_file_fails_closed(self):
        """@tc TC-API03-002-S21"""
        with pytest.raises(ServiceUnavailableException):
            FaceCropLivePersonService(Face(), paths=("a.onnx", "b.onnx")).score(PIC)


class TestBurstFramesOfDifferentSizes:
    def test_frames_of_different_sizes_are_a_client_error_not_a_fault(self):
        """@tc TC-API03-002-S22"""
        from libs.ml_runtime import InvalidImageException, OpenCvBurstSignalsService

        small = DecodedImage(10, 10, numpy.zeros((10, 10, 3), dtype=numpy.uint8))
        large = DecodedImage(20, 20, numpy.zeros((20, 20, 3), dtype=numpy.uint8))
        with pytest.raises(InvalidImageException):
            OpenCvBurstSignalsService().burst_signals([small, large])
