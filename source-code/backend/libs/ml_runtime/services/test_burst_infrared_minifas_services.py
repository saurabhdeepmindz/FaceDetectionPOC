"""
@file     libs/ml_runtime/services/test_burst_infrared_minifas_services.py
@module   Device API: live person
@description
  Tests of the burst signals, the infrared statistics and the MiniFASNet scorer, on small made-up pictures and fake model sessions.
  In plain words: the measuring maths is proved with numbers; the real model files and OpenCV are not needed here.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-API03-002, US-API03-005
@subtask  ST-API03-002-BE-08, ST-API03-002-BE-09, ST-API03-005-BE-03
"""
import numpy
import pytest

from libs.common import ServiceUnavailableException
from libs.ml_runtime import (
    DecodedImage,
    InvalidImageException,
    MiniFasNetLivePersonService,
    OpenCvBurstSignalsService,
    OpenCvInfraredStatsService,
)


def picture(value: float, size: int = 40, colour: bool = True) -> DecodedImage:
    shape = (size, size, 3) if colour else (size, size)
    return DecodedImage(size, size, numpy.full(shape, value, dtype=numpy.uint8))


def shift_flow(dx: float, dy: float):
    return lambda a, b: numpy.dstack([numpy.full(a.shape, dx, dtype=numpy.float32), numpy.full(a.shape, dy, dtype=numpy.float32)])


class TestBurstSignals:
    """
    @class TestBurstSignals
    @story US-API03-002
    @subtask ST-API03-002-BE-09
    In plain words: the five burst figures on made-up photos.
    """

    def test_identical_photos_show_no_change(self):
        """
        @tc TC-API03-002-P01
        @story US-API03-002
        """
        out = OpenCvBurstSignalsService(shift_flow(0, 0)).burst_signals([picture(100), picture(100)])
        assert out.face_change == 0.0 and out.flow_speed == 0.0 and out.landmark_motion == 0.0 and out.glare == 0.0

    def test_change_flow_and_glare_are_measured(self):
        """
        @tc TC-API03-002-P02
        @story US-API03-002
        """
        out = OpenCvBurstSignalsService(shift_flow(3, 4)).burst_signals([picture(100), picture(255)])
        assert out.face_change == 155.0 and out.flow_speed == pytest.approx(5.0) and out.glare == 1.0
        assert out.rigidity == pytest.approx(1.0)  # every pixel moves alike: a flat picture
        assert out.landmark_motion == pytest.approx(5.0 / 40)

    def test_parts_moving_differently_lower_the_rigidity(self):
        """
        @tc TC-API03-002-P03
        @story US-API03-002
        """
        def mixed(a, b):
            flow = numpy.zeros(a.shape + (2,), dtype=numpy.float32)
            flow[:, : a.shape[1] // 2, 0], flow[:, a.shape[1] // 2:, 0] = 4.0, -4.0
            return flow

        assert OpenCvBurstSignalsService(mixed).burst_signals([picture(100), picture(100)]).rigidity < 0.2

    def test_bad_input_is_refused_and_missing_opencv_fails_closed(self):
        """
        @tc TC-API03-002-P04
        @story US-API03-002
        """
        service = OpenCvBurstSignalsService(shift_flow(0, 0))
        with pytest.raises(ValueError):
            service.burst_signals([picture(1)])
        with pytest.raises(InvalidImageException):  # frames of different sizes: a client error (400), R78
            service.burst_signals([picture(1), picture(1, size=20)])
        try:
            import cv2  # noqa: F401
        except ImportError:
            with pytest.raises(ServiceUnavailableException):
                OpenCvBurstSignalsService().burst_signals([picture(1), picture(2)])


class TestInfraredStats:
    """
    @class TestInfraredStats
    @story US-API03-005
    @subtask ST-API03-005-BE-03
    In plain words: contrast, brightness and face found of one infrared picture.
    """

    def test_figures_of_a_picture(self):
        """
        @tc TC-API03-005-P04
        @story US-API03-005
        """
        flat = OpenCvInfraredStatsService(lambda g: False).infrared_stats(picture(120, colour=False))
        assert (flat.contrast, flat.brightness, flat.face_found) == (0.0, 120.0, False)
        half = numpy.zeros((10, 10), dtype=numpy.uint8)
        half[:, 5:] = 200
        out = OpenCvInfraredStatsService(lambda g: True).infrared_stats(DecodedImage(10, 10, half))
        assert out.brightness == 100.0 and out.contrast == 100.0 and out.face_found is True

    def test_empty_picture_refused(self):
        """
        @tc TC-API03-005-P05
        @story US-API03-005
        """
        with pytest.raises(ValueError):
            OpenCvInfraredStatsService(lambda g: True).infrared_stats(DecodedImage(0, 0, numpy.zeros((0, 0))))


class Session:
    def __init__(self, logits) -> None:
        self.logits = logits

    def get_inputs(self):
        return [type("I", (), {"name": "input"})()]

    def run(self, _outputs, feed):
        assert feed["input"].shape == (1, 3, 80, 80)
        return [numpy.array([self.logits])]


class TestMiniFasNet:
    """
    @class TestMiniFasNet
    @story US-API03-002
    @subtask ST-API03-002-BE-08
    In plain words: the two models are combined into one real score.
    """

    def test_real_and_spoof_answers(self):
        """
        @tc TC-API03-002-P05
        @story US-API03-002
        """
        real = MiniFasNetLivePersonService(sessions=(Session([-3, 6, -3]), Session([-3, 5, -3]))).score(picture(90))
        assert real.labelled_real is True and real.real_score > 0.99
        spoof = MiniFasNetLivePersonService(sessions=(Session([6, -3, -3]), Session([5, -3, 0]))).score(picture(90))
        assert spoof.labelled_real is False and spoof.real_score < 0.01

    def test_bad_answer_or_picture_refused(self):
        """
        @tc TC-API03-002-P06
        @story US-API03-002
        """
        with pytest.raises(ValueError):
            MiniFasNetLivePersonService(sessions=(Session([1, 2]), Session([1, 2]))).score(picture(90))
        with pytest.raises(ValueError):
            MiniFasNetLivePersonService(sessions=(Session([1, 2, 3]),) * 2).score(picture(90, colour=False))

    def test_missing_model_file_fails_closed(self, tmp_path):
        """
        @tc TC-API03-002-P07
        @story US-API03-002
        @owasp A08 AC-SEC-API-03-01
        """
        with pytest.raises(ServiceUnavailableException):
            MiniFasNetLivePersonService().score(picture(90))
        with pytest.raises(ServiceUnavailableException):
            MiniFasNetLivePersonService(paths=(tmp_path / "a.onnx", tmp_path / "b.onnx")).score(picture(90))
        broken = tmp_path / "bad.onnx"
        broken.write_bytes(b"not a model")
        with pytest.raises(ServiceUnavailableException):
            MiniFasNetLivePersonService(paths=(broken, broken)).score(picture(90))
