"""
@file     libs/ml_runtime/services/opencv_picture_stats_service.py
@module   Device API: presence gate
@description
  Measures how sharp and how bright one picture is.
  In plain words: sharpness is the variance of the Laplacian of the grey picture (edge strength); brightness is the mean of the grey picture from 0 to 255.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R78)
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-14
"""
from typing import Any

from libs.ml_runtime.ports.image_decoder_port import DecodedImage


class OpenCvPictureStatsService:
    """
    @class OpenCvPictureStatsService
    @story US-API01-002
    @subtask ST-API01-002-BE-14
    In plain words: `stats(image)` returns `(sharpness, brightness)` of a colour picture (numpy, blue-green-red).
    @dependencies opencv (loaded on first use)
    Class RTM: US-API01-002 | ST-API01-002-BE-14 | no contract
    """

    def __init__(self, cv2_module: Any = None) -> None:
        self._cv2 = cv2_module

    def stats(self, image: DecodedImage) -> tuple[float, float]:
        """
        @method OpenCvPictureStatsService.stats
        @story US-API01-002
        """
        import numpy

        cv2 = self._cv2
        if cv2 is None:
            import cv2  # noqa: PLC0415
        pixels = numpy.asarray(image.pixels)
        if pixels.ndim != 3 or pixels.shape[2] != 3 or 0 in pixels.shape[:2]:
            raise ValueError("a colour picture is needed")
        grey = cv2.cvtColor(pixels, cv2.COLOR_BGR2GRAY)
        return float(cv2.Laplacian(grey, cv2.CV_64F).var()), float(grey.mean())
