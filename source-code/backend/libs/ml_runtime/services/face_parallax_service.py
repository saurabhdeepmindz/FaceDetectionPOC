"""
@file     libs/ml_runtime/services/face_parallax_service.py
@module   Device API: live person
@description
  Measures how much the nose moves against the rest of the face between photos (nose parallax).
  In plain words: a real head is round, so when it turns the nose moves differently from the eyes and mouth; a flat photo or a screen moves as one flat sheet and the nose stays where the sheet puts it.
  `measure(images)` fits the eye and mouth-corner points of one photo to the next with a flat (affine) transform and reports how far the nose is from where that transform puts it, as a share
  of the distance between the eyes. Only the five landmarks of the detector are used; nothing is stored.
@author   Project team
@version  0.1.0
@lld      EPIC-API-03
@lld-file docs/modules/API/lld/EPIC-API-03/LLD-EPIC-API-03-live-person-check-v0.2.md
@pseudo-source none (R114)
@lld-synced v0.2
@status   built
@story    US-API03-021
@subtask  ST-API03-021-BE-01
"""
import itertools
import math
from dataclasses import dataclass

from libs.ml_runtime.ports.face_detector_port import FaceDetectorPort
from libs.ml_runtime.ports.image_decoder_port import DecodedImage

NOSE = 2
FRAME = (0, 1, 3, 4)  # left eye, right eye, left mouth corner, right mouth corner


@dataclass(frozen=True)
class ParallaxReading:
    """`value`: the largest nose residual of any pair of photos, as a share of the eye distance; `motion`: the largest movement of the four frame points between two photos, same unit."""

    value: float
    motion: float


class FaceParallaxService:
    """
    @class FaceParallaxService
    @story US-API03-021
    @subtask ST-API03-021-BE-01
    In plain words: `measure(images)` returns a `ParallaxReading`, or None when any photo has no face with five landmarks.
    @dependencies FaceDetectorPort
    Class RTM: US-API03-021 | ST-API03-021-BE-01 | no contract
    """

    def __init__(self, detector: FaceDetectorPort) -> None:
        self._detector = detector

    def measure(self, images: list[DecodedImage]) -> ParallaxReading | None:
        """
        @method FaceParallaxService.measure
        @story US-API03-021
        """
        points = [self._landmarks(image) for image in images]
        if len(points) < 2 or any(p is None for p in points):
            return None
        values, motions = [], []
        for a, b in itertools.combinations(points, 2):
            eye = math.dist(a[0], a[1])  # type: ignore[index]
            if eye <= 1.0:
                return None
            residual = self._nose_residual(a, b)  # type: ignore[arg-type]
            if residual is None:
                return None
            values.append(residual / eye)
            motions.append(max(math.dist(a[i], b[i]) for i in FRAME) / eye)  # type: ignore[index]
        return ParallaxReading(max(values), max(motions))

    def _landmarks(self, image: DecodedImage) -> list[tuple[float, float]] | None:
        faces = self._detector.detect(image)
        if not faces:
            return None
        main = max(faces, key=lambda f: f.width * f.height)
        return list(main.landmarks) if len(main.landmarks) == 5 else None

    @staticmethod
    def _nose_residual(a: list[tuple[float, float]], b: list[tuple[float, float]]) -> float | None:
        """Fits the four frame points of `a` to those of `b` with an affine map (least squares), then the distance of the nose of `b` from the map of the nose of `a`."""
        import numpy

        source = numpy.array([[a[i][0], a[i][1], 1.0] for i in FRAME])
        target = numpy.array([b[i] for i in FRAME], dtype=float)
        solution, *_ = numpy.linalg.lstsq(source, target, rcond=None)
        predicted = numpy.array([a[NOSE][0], a[NOSE][1], 1.0]) @ solution
        residual = float(numpy.linalg.norm(predicted - numpy.array(b[NOSE], dtype=float)))
        return residual if math.isfinite(residual) else None
