"""
@file     libs/ml_runtime/services/yunet_face_detector_service.py
@module   Device API: presence gate
@description
  Finds faces and their five landmarks with the OpenCV YuNet model (MIT licence).
  In plain words: gives every face in a picture as a box with a confidence and five landmark points; the model file is checked against the manifest first.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R78)
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-14
"""
import threading
from pathlib import Path
from typing import Any

from libs.common import ServiceUnavailableException
from libs.ml_runtime.ports.face_detector_port import DetectedFace
from libs.ml_runtime.ports.image_decoder_port import DecodedImage

SCORE_THRESHOLD = 0.7
NMS_THRESHOLD = 0.3
TOP_K = 20


class YuNetFaceDetectorService:
    """
    @class YuNetFaceDetectorService
    @story US-API04-001
    @subtask ST-API04-001-BE-14
    In plain words: `detect(image)` returns the faces of a colour picture (numpy, blue-green-red), best first. The model is loaded on first use; a missing
    file, a failed manifest check or a failed load is a 503 (fail closed). YuNet keeps state between calls, so one call runs at a time.
    @dependencies opencv (loaded on first use), ModelIntegrityService
    Class RTM: US-API04-001 | ST-API04-001-BE-14 | no contract
    """

    def __init__(self, model_path: str | Path | None = None, integrity: Any = None, detector: Any = None, cv2_module: Any = None) -> None:
        self._path, self._integrity, self._detector, self._cv2 = model_path, integrity, detector, cv2_module
        self._lock = threading.Lock()

    def warm_up(self) -> None:
        """Loads the model and runs it once on a blank picture, so the first real call is not slow."""
        import numpy

        detector = self._load()
        with self._lock:
            detector.setInputSize((64, 64))
            detector.detect(numpy.zeros((64, 64, 3), dtype=numpy.uint8))

    def detect(self, image: DecodedImage) -> list[DetectedFace]:
        """
        @method YuNetFaceDetectorService.detect
        @story US-API04-001
        """
        import numpy

        pixels = numpy.asarray(image.pixels)
        if pixels.ndim != 3 or pixels.shape[2] != 3 or 0 in pixels.shape[:2]:
            raise ValueError("a colour picture is needed")
        height, width = pixels.shape[:2]
        detector = self._load()
        with self._lock:
            detector.setInputSize((int(width), int(height)))
            _, rows = detector.detect(pixels)
        if rows is None:
            return []
        faces = [self._face(row) for row in rows]
        return sorted(faces, key=lambda f: f.confidence, reverse=True)

    @staticmethod
    def _face(row: Any) -> DetectedFace:
        values = [float(v) for v in row]
        points = tuple((values[4 + 2 * i], values[5 + 2 * i]) for i in range(5))
        return DetectedFace(values[0], values[1], values[2], values[3], values[14], points)

    def _load(self) -> Any:
        if self._detector is not None:
            return self._detector
        if self._path is None or not Path(self._path).is_file():
            raise ServiceUnavailableException()
        try:
            if self._integrity is not None:
                self._integrity.verify_file(self._path)
            cv2 = self._cv2
            if cv2 is None:
                import cv2  # noqa: PLC0415
            self._detector = cv2.FaceDetectorYN.create(str(self._path), "", (320, 320), SCORE_THRESHOLD, NMS_THRESHOLD, TOP_K)
        except Exception:  # noqa: BLE001
            raise ServiceUnavailableException() from None
        return self._detector
