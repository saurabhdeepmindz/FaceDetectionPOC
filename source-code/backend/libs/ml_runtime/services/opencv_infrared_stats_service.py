

from collections.abc import Callable
from typing import Any

from libs.common import ServiceUnavailableException
from libs.ml_runtime.ports.image_decoder_port import DecodedImage
from libs.ml_runtime.ports.infrared_stats_port import InfraredStats


class OpenCvInfraredStatsService:
    """
    @class OpenCvInfraredStatsService
    @story US-API03-005
    @subtask ST-API03-005-BE-03
    In plain words: `infrared_stats(image)` returns the contrast (spread of grey, 0 to 255), the mean brightness (0 to 255) and whether a face is found; the picture is not kept.
    @dependencies numpy; cv2 face finder on first use unless one is given
    Class RTM: US-API03-005 | ST-API03-005-BE-03 | no contract
    """

    def __init__(self, face_finder: Callable[[Any], bool] | None = None) -> None:
        self._finder = face_finder

    def infrared_stats(self, image: DecodedImage) -> InfraredStats:
        """
        @method OpenCvInfraredStatsService.infrared_stats
        @story US-API03-005
        """
        import numpy

        gray = numpy.asarray(image.pixels, dtype=numpy.float32)
        if gray.ndim == 3:
            gray = gray.mean(axis=2)
        if gray.ndim != 2 or 0 in gray.shape:
            raise ValueError("a picture is needed")
        return InfraredStats(contrast=float(gray.std()), brightness=float(gray.mean()), face_found=bool(self._find(gray)))

    def _find(self, gray: Any) -> bool:
        if self._finder is not None:
            return self._finder(gray)
        try:
            import cv2
            import numpy

            cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
            return len(cascade.detectMultiScale(gray.astype(numpy.uint8))) > 0
        except ImportError:
            raise ServiceUnavailableException() from None
