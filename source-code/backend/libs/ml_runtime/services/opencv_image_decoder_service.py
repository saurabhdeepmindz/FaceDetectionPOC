"""
@file     libs/ml_runtime/services/opencv_image_decoder_service.py
@module   Platform security
@description
  Decodes a picture with OpenCV, in memory only.
  In plain words: bytes in, a `DecodedImage` out; an unreadable picture is INVALID_IMAGE; a big one is made smaller first.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/ml_runtime/services/opencv_image_decoder_service.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-04
"""

from typing import Any

from libs.common import ServiceUnavailableException
from libs.ml_runtime.errors.invalid_image_exception import InvalidImageException
from libs.ml_runtime.ports.image_decoder_port import DecodedImage

MAX_SIDE = 1280


class OpenCvImageDecoderService:
    """
    @class OpenCvImageDecoderService
    @story US-API01-002
    @subtask ST-API01-002-BE-04
    In plain words: `decode(data)` returns a colour `DecodedImage` no larger than `max_side` on its long side. OpenCV is imported only here
    (rule B16) and only when first used; if it is not installed the call fails closed (503). Nothing is written to disk.
    @dependencies cv2 (optional at import time), numpy
    Class RTM: US-API01-002 | ST-API01-002-BE-04 | no contract
    """

    def __init__(self, cv2_module: Any = None, max_side: int = MAX_SIDE) -> None:
        self._cv2, self._max_side = cv2_module, max_side

    def decode(self, data: bytes) -> DecodedImage:
        """
        @method OpenCvImageDecoderService.decode
        @story US-API01-002
        """
        import numpy

        cv2 = self._module()
        image = cv2.imdecode(numpy.frombuffer(data, dtype=numpy.uint8), cv2.IMREAD_COLOR) if data else None
        if image is None or getattr(image, "ndim", 0) != 3 or 0 in image.shape[:2]:
            raise InvalidImageException()
        image = self._downscale(cv2, image)
        height, width = image.shape[:2]
        return DecodedImage(int(width), int(height), image)

    def _downscale(self, cv2: Any, image: Any) -> Any:
        """
        @method OpenCvImageDecoderService._downscale
        @story US-API01-002
        A picture whose long side is over the limit is made smaller with the same proportions.
        """
        height, width = image.shape[:2]
        longest = max(height, width)
        if longest <= self._max_side:
            return image
        scale = self._max_side / longest
        return cv2.resize(image, (max(1, round(width * scale)), max(1, round(height * scale))), interpolation=cv2.INTER_AREA)

    def _module(self) -> Any:
        if self._cv2 is not None:
            return self._cv2
        try:
            import cv2
        except ImportError:
            raise ServiceUnavailableException() from None
        self._cv2 = cv2
        return cv2
