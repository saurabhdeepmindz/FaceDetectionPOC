"""
@file     libs/ml_runtime/services/low_light_enhancer_service.py
@module   Device API: live-person check
@description
  Brightens a dim face before the live-person models score it (light levels only, colours kept).
  In plain words: a face in a dim corridor looks flat to the models and is wrongly taken for a photo; this lifts the light of the picture and leaves the colour casts of a screen or a print alone.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R104)
@lld-synced v0.2
@status   built
@story    US-API03-017
@subtask  ST-API03-017-BE-01
"""
from typing import Any

DARK_FACE = 58.0  # a face darker than this gets the stronger lift
STRONG_GAMMA, SOFT_GAMMA = 0.72, 0.84
CLIP_LIMIT, TILE = 1.8, (8, 8)


class LowLightEnhancerService:
    """
    @class LowLightEnhancerService
    @story US-API03-017
    @subtask ST-API03-017-BE-01
    In plain words: `face_brightness(pixels, box)` is the mean grey level (0 to 255) of the face box; `brighten(pixels, brightness)` returns a new picture
    whose lightness channel is evened out (CLAHE) and lifted (gamma 0.72 when the face is darker than 58, else 0.84). The colour channels are not touched.
    The input is never changed. A missing OpenCV raises ImportError; the caller then scores the original picture.
    @dependencies opencv and numpy (loaded on first use)
    Class RTM: US-API03-017 | ST-API03-017-BE-01 | no contract
    """

    def __init__(self, cv2_module: Any = None) -> None:
        self._cv2 = cv2_module

    def face_brightness(self, pixels: Any, box: tuple[int, int, int, int]) -> float:
        """
        @method LowLightEnhancerService.face_brightness
        @story US-API03-017
        `box` is (left, top, width, height) in pixels. An empty box gives 255.0 (never dim), so a bad box can never switch the lift on.
        """
        import numpy

        left, top, width, height = (max(0, int(v)) for v in box)
        crop = numpy.asarray(pixels)[top : top + height, left : left + width]
        if crop.size == 0:
            return 255.0
        return float(crop.mean(axis=2).mean()) if crop.ndim == 3 else float(crop.mean())

    def brighten(self, pixels: Any, brightness: float) -> Any:
        """
        @method LowLightEnhancerService.brighten
        @story US-API03-017
        """
        import numpy

        cv2 = self._cv2
        if cv2 is None:
            import cv2  # noqa: PLC0415
        lightness, a, b = cv2.split(cv2.cvtColor(numpy.asarray(pixels, dtype=numpy.uint8), cv2.COLOR_BGR2LAB))
        even = cv2.createCLAHE(clipLimit=CLIP_LIMIT, tileGridSize=TILE).apply(lightness)
        gamma = STRONG_GAMMA if brightness < DARK_FACE else SOFT_GAMMA
        table = numpy.array([min(255, int(((i / 255.0) ** gamma) * 255.0)) for i in range(256)], dtype=numpy.uint8)
        return cv2.cvtColor(cv2.merge((cv2.LUT(even, table), a, b)), cv2.COLOR_LAB2BGR)
