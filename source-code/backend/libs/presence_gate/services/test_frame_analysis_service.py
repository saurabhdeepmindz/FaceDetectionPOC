"""
@file     libs/presence_gate/services/test_frame_analysis_service.py
@module   Device API: presence gate
@description
  Tests of the frame analysis.
  In plain words: faces and angles from the ports; any model failure is 503, never a pass.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/services/test_frame_analysis_service.py
@lld-synced v0.1
@status   built
@story    US-API04-002
@subtask  ST-API04-002-BE-03
@contract C-API04-02
"""

import pytest

from libs.common import ServiceUnavailableException
from libs.ml_runtime import (
    DecodedImage,
    DetectedFace,
    HeadPose,
    InvalidImageException,
    ModelIntegrityException,
)
from libs.presence_gate import FrameAnalysisService, GateModelUnavailableException


class Decoder:
    def decode(self, data):
        if data == b"bad":
            raise InvalidImageException()
        return DecodedImage(640, 480, data)


class Detector:
    def __init__(self, faces=None, error=None) -> None:
        self.faces = [DetectedFace(100, 100, 200, 250, 0.9)] if faces is None else faces
        self.error = error

    def detect(self, image):
        if self.error:
            raise self.error
        return self.faces


class Pose:
    def __init__(self, error=None) -> None:
        self.error = error

    def estimate(self, image, face):
        if self.error:
            raise self.error
        return HeadPose(3.0, -2.0, 1.0)


class Integrity:
    def __init__(self, fail=False) -> None:
        self.fail, self.calls = fail, 0

    def verify_all(self):
        self.calls += 1
        if self.fail:
            raise ModelIntegrityException("checksum")


class TestFrameAnalysis:
    """
    @class TestFrameAnalysis
    @story US-API04-002
    @subtask ST-API04-002-BE-03
    In plain words: the tests of the frame analysis.
    """

    def test_faces_carry_box_confidence_and_angles(self):
        """
        @tc TC-API04-002-J01
        @story US-API04-002
        """
        out = FrameAnalysisService(Decoder(), Detector(), Pose(), Integrity()).analyse(b"ok")
        assert (out.width, out.height, out.count()) == (640, 480, 1)
        face = out.largest()
        assert (face.height, face.confidence, face.yaw, face.pitch, face.roll) == (250, 0.9, 3.0, -2.0, 1.0)
        assert FrameAnalysisService(Decoder(), Detector([]), Pose()).analyse(b"ok").count() == 0

    def test_a_bad_picture_is_invalid_image_not_a_model_failure(self):
        """
        @tc TC-API04-002-P01
        @story US-API04-002
        """
        with pytest.raises(InvalidImageException):
            FrameAnalysisService(Decoder(), Detector(), Pose()).analyse(b"bad")

    @pytest.mark.parametrize("make", [
        lambda: FrameAnalysisService(Decoder(), Detector(error=RuntimeError("x")), Pose()),
        lambda: FrameAnalysisService(Decoder(), Detector(), Pose(error=OSError("x"))),
        lambda: FrameAnalysisService(Decoder(), Detector(), Pose(), Integrity(fail=True))])
    def test_a_model_failure_or_a_checksum_mismatch_is_503_never_a_pass(self, make):
        """
        @tc TC-API04-002-S01
        @story US-API04-002
        @owasp A08 AC-SEC-API-04-08
        """
        with pytest.raises(GateModelUnavailableException) as seen:
            make().analyse(b"ok")
        assert isinstance(seen.value, ServiceUnavailableException) and seen.value.http_status == 503 and "checksum" not in str(seen.value)
