"""
@file     libs/ml_runtime/services/test_opencv_image_decoder_service.py
@module   Platform security
@description
  Tests of the OpenCV decoder with a stand-in OpenCV.
  In plain words: decode, a failed decode, a big picture made smaller, OpenCV missing is 503. The real OpenCV is not installed here.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/ml_runtime/services/test_opencv_image_decoder_service.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-14
"""

import numpy
import pytest

from libs.common import ServiceUnavailableException
from libs.ml_runtime import InvalidImageException
from libs.ml_runtime.services.opencv_image_decoder_service import OpenCvImageDecoderService


class FakeCv2:
    IMREAD_COLOR, INTER_AREA = 1, 3

    def __init__(self, shape=(480, 640, 3)) -> None:
        self.shape, self.resized = shape, None

    def imdecode(self, array, flag):
        return None if bytes(array) == b"bad" else numpy.zeros(self.shape, dtype=numpy.uint8)

    def resize(self, image, size, interpolation):
        self.resized = size
        return numpy.zeros((size[1], size[0], 3), dtype=numpy.uint8)


class TestOpenCvDecoder:
    """
    @class TestOpenCvDecoder
    @story US-API01-002
    @subtask ST-API01-002-BE-14
    In plain words: the tests of the OpenCV decoder (with a stand-in OpenCV).
    """

    def test_decode_gives_size_and_pixels(self):
        """
        @tc TC-API01-002-J01
        @story US-API01-002
        """
        out = OpenCvImageDecoderService(FakeCv2()).decode(b"ok")
        assert (out.width, out.height) == (640, 480) and out.pixels.shape == (480, 640, 3)

    @pytest.mark.parametrize("data", [b"", b"bad"])
    def test_an_unreadable_picture_is_invalid_image(self, data):
        """
        @tc TC-API01-002-P01
        @story US-API01-002
        """
        with pytest.raises(InvalidImageException):
            OpenCvImageDecoderService(FakeCv2()).decode(data)

    def test_a_grey_or_empty_array_is_refused(self):
        """
        @tc TC-API01-002-P02
        @story US-API01-002
        """
        for shape in ((480, 640), (0, 640, 3)):
            with pytest.raises(InvalidImageException):
                OpenCvImageDecoderService(FakeCv2(shape)).decode(b"ok")

    def test_a_big_picture_is_made_smaller_with_the_same_proportions(self):
        """
        @tc TC-API01-002-J02
        @story US-API01-002
        """
        cv2 = FakeCv2((3000, 4000, 3))
        out = OpenCvImageDecoderService(cv2).decode(b"ok")
        assert cv2.resized == (1280, 960) and (out.width, out.height) == (1280, 960)
        small = FakeCv2((480, 1280, 3))
        OpenCvImageDecoderService(small).decode(b"ok")
        assert small.resized is None

    def test_a_missing_opencv_fails_closed(self, monkeypatch):
        """
        @tc TC-API01-002-S01
        @story US-API01-002
        """
        import builtins
        real = builtins.__import__

        def no_cv2(name, *args, **kwargs):
            if name == "cv2":
                raise ImportError("no cv2")
            return real(name, *args, **kwargs)

        monkeypatch.setattr(builtins, "__import__", no_cv2)
        with pytest.raises(ServiceUnavailableException):
            OpenCvImageDecoderService().decode(b"ok")
