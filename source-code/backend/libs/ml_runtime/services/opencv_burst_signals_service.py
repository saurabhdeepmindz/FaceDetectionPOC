

import itertools
from collections.abc import Callable
from typing import Any

from libs.common import ServiceUnavailableException
from libs.ml_runtime.errors.invalid_image_exception import InvalidImageException
from libs.ml_runtime.ports.burst_signals_port import BurstSignals
from libs.ml_runtime.ports.image_decoder_port import DecodedImage

FACE_ZONE = (0.25, 0.75)  # the middle half of the picture stands in for the face box until the detector is wired
GLARE_LEVEL = 250
POINTS = ((0.35, 0.40), (0.65, 0.40), (0.50, 0.55), (0.40, 0.70), (0.60, 0.70))  # eyes, nose, mouth corners as shares of the picture


class OpenCvBurstSignalsService:
    """
    @class OpenCvBurstSignalsService
    @story US-API03-002
    @subtask ST-API03-002-BE-09
    In plain words: `burst_signals(images)` measures 2 to 5 photos: the biggest pixel change in the face zone (0 to 255), how rigid and how fast the whole
    flow moves (pixels), how much five face points move (share of the width) and the share of glare. Only the optical flow needs OpenCV.
    @dependencies numpy; cv2 (first use, only for the flow)
    Class RTM: US-API03-002 | ST-API03-002-BE-09 | no contract
    """

    def __init__(self, flow: Callable[[Any, Any], Any] | None = None) -> None:
        self._flow_fn = flow

    def burst_signals(self, images: list[DecodedImage]) -> BurstSignals:
        """
        @method OpenCvBurstSignalsService.burst_signals
        @story US-API03-002
        """
        if len(images) < 2:
            raise ValueError("a burst has at least two photos")
        grays = [self._gray(i) for i in images]
        if len({g.shape for g in grays}) != 1:
            raise InvalidImageException()  # the frames of one call must come from the same camera and size: a client error (400), not a fault
        pairs = list(itertools.pairwise(grays))
        flows = [self._flow(a, b) for a, b in pairs]
        speeds = [float(self._magnitude(f).mean()) for f in flows]
        return BurstSignals(face_change=max(self._face_change(a, b) for a, b in pairs), rigidity=min(self._rigidity(f) for f in flows),
                            flow_speed=max(speeds), landmark_motion=max(self._landmark_motion(f) for f in flows), glare=max(self._glare(g) for g in grays))

    @staticmethod
    def _gray(image: DecodedImage) -> Any:
        import numpy

        pixels = numpy.asarray(image.pixels, dtype=numpy.float32)
        if pixels.ndim == 3:
            pixels = pixels.mean(axis=2)
        if pixels.ndim != 2 or 0 in pixels.shape:
            raise ValueError("a picture is needed")
        return pixels

    @staticmethod
    def _zone(array: Any) -> Any:
        h, w = array.shape[:2]
        return array[int(h * FACE_ZONE[0]):int(h * FACE_ZONE[1]), int(w * FACE_ZONE[0]):int(w * FACE_ZONE[1])]

    def _face_change(self, before: Any, after: Any) -> float:
        """The mean absolute pixel change inside the face zone between two photos (0 to 255)."""
        import numpy

        return float(numpy.abs(self._zone(after) - self._zone(before)).mean())

    def _flow(self, before: Any, after: Any) -> Any:
        """The movement of every pixel from one photo to the next, as an array of (dx, dy)."""
        if self._flow_fn is not None:
            return self._flow_fn(before, after)
        try:
            import cv2
            import numpy

            return cv2.calcOpticalFlowFarneback(before.astype(numpy.uint8), after.astype(numpy.uint8), None, 0.5, 3, 15, 3, 5, 1.2, 0)
        except ImportError:
            raise ServiceUnavailableException() from None

    @staticmethod
    def _magnitude(flow: Any) -> Any:
        import numpy

        return numpy.hypot(flow[..., 0], flow[..., 1])

    def _rigidity(self, flow: Any) -> float:
        """1 when every pixel of the face zone moves the same way (a flat picture), lower when parts move differently (a real, turning face)."""
        import numpy

        zone = self._zone(flow).reshape(-1, 2)
        mean = zone.mean(axis=0)
        spread = float(numpy.linalg.norm(zone - mean, axis=1).mean())
        size = float(numpy.linalg.norm(mean))
        return 1.0 if size + spread == 0 else float(max(0.0, min(1.0, size / (size + spread))))

    @staticmethod
    def _landmark_motion(flow: Any) -> float:
        """The mean movement at five face points, as a share of the picture width."""
        import numpy

        h, w = flow.shape[:2]
        moves = [float(numpy.hypot(*flow[int(h * y), int(w * x)])) for x, y in POINTS]
        return sum(moves) / len(moves) / w

    def _glare(self, gray: Any) -> float:
        """The share of face-zone pixels that are almost white."""
        return float((self._zone(gray) >= GLARE_LEVEL).mean())
