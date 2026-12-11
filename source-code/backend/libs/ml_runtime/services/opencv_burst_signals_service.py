

import itertools
from collections.abc import Callable
from typing import Any

from libs.common import ServiceUnavailableException
from libs.ml_runtime.errors.invalid_image_exception import InvalidImageException
from libs.ml_runtime.ports.burst_signals_port import BurstSignals
from libs.ml_runtime.ports.image_decoder_port import DecodedImage

FACE_ZONE = (0.25, 0.75)  # the middle half of the picture stands in for the face box until the detector is wired
GLARE_LEVEL = 250
RING = (0.12, 0.88)  # the band just outside the face zone: from the edge of the zone out to this share of the picture
MIN_FACE_MOVE = 0.3  # pixels of average movement inside the face zone below which the ring ratio is not measured
MOIRE_BAND = (0.12, 0.5)  # cycles per pixel: the middle and high frequencies where the pixel grid of a screen shows
MOIRE_BINS = 24
FLASH_DIRECTIONS = {"red": (1, 0, 0), "green": (0, 1, 0), "blue": (0, 0, 1), "yellow": (1, 1, 0), "white": (1, 1, 1)}  # R, G, B of the colour the terminal shows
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

    def burst_signals(self, images: list[DecodedImage], flash: tuple[str, ...] | None = None) -> BurstSignals:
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
        busiest = flows[speeds.index(max(speeds))]
        return BurstSignals(face_change=max(self._face_change(a, b) for a, b in pairs), rigidity=min(self._rigidity(f) for f in flows),
                            flow_speed=max(speeds), landmark_motion=max(self._landmark_motion(f) for f in flows), glare=max(self._glare(g) for g in grays),
                            ring_ratio=self._ring_ratio(busiest), moire=min(self._moire(g) for g in grays), **self._flash_fields(images, flash))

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

    def _ring_ratio(self, flow: Any) -> float:
        """The mean movement in the band just outside the face zone divided by the mean movement inside it (0 to 2). A held photo or phone moves with its border, so the
        ratio is near 1; a real head moves against a still background, so it is small. 0 when the face zone hardly moves (the ratio means nothing then)."""
        import numpy

        magnitude = self._magnitude(flow)
        h, w = magnitude.shape[:2]
        inside = float(self._zone(magnitude).mean())
        if inside < MIN_FACE_MOVE:
            return 0.0
        outer = numpy.ones((h, w), dtype=bool)
        outer[: int(h * (1 - RING[1])), :] = False
        outer[int(h * RING[1]):, :] = False
        outer[:, : int(w * (1 - RING[1]))] = False
        outer[:, int(w * RING[1]):] = False
        outer[int(h * FACE_ZONE[0]):int(h * FACE_ZONE[1]), int(w * FACE_ZONE[0]):int(w * FACE_ZONE[1])] = False
        around = float(magnitude[outer].mean()) if outer.any() else 0.0
        return float(min(2.0, around / inside))

    def _flash_fields(self, images: list[DecodedImage], flash: tuple[str, ...] | None) -> dict[str, Any]:
        """R114: `flash_response` and `flash_measured` when one coloured photo was taken for each flash colour; empty otherwise (the defaults say "not measured")."""
        response = self._flash_response(images, flash)
        return {} if response is None else {"flash_response": response, "flash_measured": True}

    def _flash_response(self, images: list[DecodedImage], flash: tuple[str, ...] | None) -> float | None:
        """The face zone's mean colour of each photo is turned into shares of red, green and blue; minus the burst's average share, it is the tint of that photo. The tint is
        projected on the direction of the colour shown for that photo (its share minus an equal third each); white shows none and is skipped. The mean of those projections is
        positive when the face takes on the colour of the screen, about zero for a picture that does not react to the light. None when it cannot be told."""
        import numpy

        if not flash or len(flash) != len(images):
            return None
        means = []
        for image in images:
            pixels = numpy.asarray(image.pixels, dtype=numpy.float32)
            if pixels.ndim != 3 or pixels.shape[2] < 3:
                return None
            zone = self._zone(pixels)[..., :3].reshape(-1, 3).mean(axis=0)  # B, G, R order of the decoder
            total = float(zone.sum())
            if total <= 0.0:
                return None
            means.append(numpy.array([zone[2], zone[1], zone[0]]) / total)
        average = numpy.mean(means, axis=0)
        parts = []
        for share, name in zip(means, flash, strict=True):
            direction = FLASH_DIRECTIONS.get(name)
            if direction is None:
                return None
            wanted = numpy.array(direction, dtype=float)
            wanted = wanted / wanted.sum() - 1.0 / 3.0
            size = float(numpy.linalg.norm(wanted))
            if size > 1e-9:
                parts.append(float(numpy.dot(share - average, wanted / size)))
        return float(numpy.mean(parts)) if len(parts) >= 2 else None

    def _moire(self, gray: Any) -> float:
        """The strongest peak of the spectrum of the face zone in the middle and high frequencies, divided by the average level at the same frequency (so the natural fall of
        a photo's spectrum does not count). Natural skin gives a small number (a few); the pixel grid of a screen photographed again gives a very large one."""
        import numpy

        zone = self._zone(gray)
        if min(zone.shape) < 32:
            return 0.0
        zone = zone - zone.mean()
        window = numpy.outer(numpy.hanning(zone.shape[0]), numpy.hanning(zone.shape[1]))
        spectrum = numpy.abs(numpy.fft.fftshift(numpy.fft.fft2(zone * window)))
        fy = numpy.fft.fftshift(numpy.fft.fftfreq(zone.shape[0]))[:, None]
        fx = numpy.fft.fftshift(numpy.fft.fftfreq(zone.shape[1]))[None, :]
        radius = numpy.hypot(fx, fy)
        band = (radius >= MOIRE_BAND[0]) & (radius <= MOIRE_BAND[1])
        if not band.any():
            return 0.0
        bins = numpy.minimum((radius[band] / MOIRE_BAND[1] * MOIRE_BINS).astype(int), MOIRE_BINS - 1)
        level = numpy.bincount(bins, weights=spectrum[band], minlength=MOIRE_BINS) / numpy.maximum(numpy.bincount(bins, minlength=MOIRE_BINS), 1)
        relative = spectrum[band] / numpy.maximum(level[bins], 1e-9)
        return float(relative.max())

    def _glare(self, gray: Any) -> float:
        """The share of face-zone pixels that are almost white."""
        return float((self._zone(gray) >= GLARE_LEVEL).mean())
