"""
@file     libs/ml_runtime/services/face_crop_live_person_service.py
@module   Device API: live-person check
@description
  Scores a picture with the two MiniFASNet models, each on its own crop around the face (2.7 times and 4.0 times the face box).
  In plain words: finds the face, cuts the two crops the models were trained on, and returns the combined real-or-spoof score.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@pseudo-source none (R78)
@lld-synced v0.1
@status   built
@story    US-API01-004, US-API03-002
@subtask  ST-API01-004-BE-02
"""
from pathlib import Path
from typing import Any

from libs.common import ServiceUnavailableException
from libs.ml_runtime.ports.face_detector_port import DetectedFace, FaceDetectorPort
from libs.ml_runtime.ports.image_decoder_port import DecodedImage
from libs.ml_runtime.ports.live_person_model_port import ModelScore
from libs.ml_runtime.services.minifasnet_live_person_service import (
    REAL_CLASS,
    SIDE,
    MiniFasNetLivePersonService,
)

SCALES = (2.7, 4.0)  # MiniFASNetV2 and MiniFASNetV1SE


class FaceCropLivePersonService:
    """
    @class FaceCropLivePersonService
    @story US-API03-002
    @subtask ST-API03-002-BE-01
    In plain words: `score(image)` detects the main face, cuts the 2.7 times crop for the first model and the 4.0 times crop for the second, resizes both to 80 by 80
    and averages their chance of "real". With no face it scores 0 (labelled not real): a picture with no face is never live. The model files are checked
    against the manifest; a missing file or failed load is a 503.
    @dependencies FaceDetectorPort, onnxruntime and opencv (loaded on first use), ModelIntegrityService
    Class RTM: US-API03-002 | ST-API03-002-BE-01 | no contract
    """

    def __init__(self, detector: FaceDetectorPort, paths: tuple[str | Path, str | Path] | None = None, integrity: Any = None, sessions: tuple[Any, Any] | None = None,
                 cv2_module: Any = None, low_light: Any = None, dim_below: float = 78.0) -> None:
        self._detector, self._cv2 = detector, cv2_module
        self._loader = MiniFasNetLivePersonService(paths, integrity, sessions)
        self._low_light, self._dim_below = low_light, dim_below  # R104: a LowLightEnhancerService, or None for no lift

    def warm_up(self) -> None:
        """Loads and runs the two live-person models once (the crop size is the same as in the plain model)."""
        self._loader.warm_up()

    def score(self, image: DecodedImage) -> ModelScore:
        """
        @method FaceCropLivePersonService.score
        @story US-API03-002
        """
        import numpy

        faces = self._detector.detect(image)
        if not faces:
            return ModelScore(real_score=0.0, labelled_real=False)
        main = max(faces, key=lambda f: f.width * f.height)
        pixels = numpy.asarray(image.pixels)
        pixels, dim = self._lifted(pixels, main)
        sessions = self._loader._load_pair()  # noqa: SLF001 (same package; keeps the file and manifest checks in one place)
        chances = []
        for session, scale in zip(sessions, SCALES, strict=True):
            crop = self._crop(pixels, main, scale)
            blob = crop.astype(numpy.float32).transpose(2, 0, 1)[None]
            chances.append(MiniFasNetLivePersonService._real_chances(session, blob))  # noqa: SLF001
        total = numpy.sum(chances, axis=0)
        return ModelScore(real_score=float(total[REAL_CLASS] / len(chances)), labelled_real=int(numpy.argmax(total)) == REAL_CLASS, low_light=dim)

    def _lifted(self, pixels: Any, face: DetectedFace) -> tuple[Any, bool]:
        """The picture brightened when the face box is dim (R104), and whether it was; unchanged when the lift is off or OpenCV is missing."""
        if self._low_light is None:
            return pixels, False
        level = self._low_light.face_brightness(pixels, (int(face.x), int(face.y), int(face.width), int(face.height)))
        if level >= self._dim_below:
            return pixels, False
        try:
            return self._low_light.brighten(pixels, level), True
        except ImportError:
            return pixels, False

    def _crop(self, pixels: Any, face: DetectedFace, scale: float) -> Any:
        """The face box grown by `scale` (not past the picture), centred on the face, resized to 80 by 80."""
        cv2 = self._cv2
        if cv2 is None:
            import cv2  # noqa: PLC0415
        height, width = pixels.shape[:2]
        scale = min((height - 1) / max(face.height, 1.0), (width - 1) / max(face.width, 1.0), scale)
        new_w, new_h = face.width * scale, face.height * scale
        cx, cy = face.x + face.width / 2, face.y + face.height / 2
        left, top = max(0, int(cx - new_w / 2)), max(0, int(cy - new_h / 2))
        right, bottom = min(width - 1, int(cx + new_w / 2)), min(height - 1, int(cy + new_h / 2))
        if right <= left or bottom <= top:
            raise ServiceUnavailableException()
        return cv2.resize(pixels[top : bottom + 1, left : right + 1], (SIDE, SIDE))
