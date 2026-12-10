"""
@file     libs/ml_runtime/services/auraface_embedder_service.py
@module   Platform security
@description
  The face template maker: AuraFace over ONNX Runtime, CPU.
  In plain words: a face picture in, a 512-number template of length one out; the picture is not kept.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/ml_runtime/services/auraface_embedder_service.py
@lld-synced v0.1
@status   built
@story    US-API01-004
@subtask  ST-API01-004-BE-02
"""

from pathlib import Path
from typing import Any

from libs.common import ServiceUnavailableException
from libs.ml_runtime.ports.face_embedder_port import FaceEmbedding
from libs.ml_runtime.ports.image_decoder_port import DecodedImage

SIDE = 112
DIMENSIONS = 512
MODEL_VERSION = "auraface-v1-r100-512d"


class AuraFaceEmbedderService:
    """
    @class AuraFaceEmbedderService
    @story US-API01-004
    @subtask ST-API01-004-BE-02
    In plain words: `embed(image)` makes the 512-number template of a face crop (a colour picture as a numpy array) with length one. The model file is checked
    against the manifest before it is loaded; if the file, the check or the session fails, the call fails closed (503). The picture is not kept.
    @dependencies onnxruntime (loaded on first use), numpy, ModelIntegrityService
    Class RTM: US-API01-004 | ST-API01-004-BE-02 | no contract
    """

    def __init__(self, model_path: str | Path | None = None, integrity: Any = None, session: Any = None, model_version: str = MODEL_VERSION) -> None:
        self._path, self._integrity, self._session, self._version = model_path, integrity, session, model_version

    def warm_up(self) -> None:
        """Loads the model and runs it once on a blank input, so the first real call is not slow."""
        import numpy

        session = self._load()
        session.run(None, {session.get_inputs()[0].name: numpy.zeros((1, 3, SIDE, SIDE), dtype=numpy.float32)})

    def embed(self, image: DecodedImage) -> FaceEmbedding:
        """
        @method AuraFaceEmbedderService.embed
        @story US-API01-004
        Resizes to 112 by 112, turns blue-green-red into red-green-blue, scales to -1..1, runs the model, then `_normalise`.
        """
        import numpy

        pixels = image.pixels
        if not isinstance(pixels, numpy.ndarray) or pixels.ndim != 3 or pixels.shape[2] != 3 or 0 in pixels.shape[:2]:
            raise ValueError("a colour picture is needed")
        rows = numpy.linspace(0, pixels.shape[0] - 1, SIDE).astype(int)
        cols = numpy.linspace(0, pixels.shape[1] - 1, SIDE).astype(int)
        small = pixels[rows][:, cols][:, :, ::-1].astype(numpy.float32)
        blob = ((small - 127.5) / 127.5).transpose(2, 0, 1)[None, :, :, :]
        session = self._load()
        output = session.run(None, {session.get_inputs()[0].name: blob})[0]
        return FaceEmbedding(self._normalise(numpy.asarray(output, dtype=numpy.float64).reshape(-1)), self._version)

    @staticmethod
    def _normalise(vector: Any) -> tuple[float, ...]:
        """
        @method AuraFaceEmbedderService._normalise
        @story US-API01-004
        Scales the vector to length one; a vector of the wrong size, with a non-number or with no length is refused.
        """
        import numpy

        if vector.shape != (DIMENSIONS,) or not numpy.isfinite(vector).all():
            raise ValueError("the model gave a template of the wrong shape")
        length = float(numpy.linalg.norm(vector))
        if length == 0.0:
            raise ValueError("the model gave an empty template")
        return tuple(float(v) for v in vector / length)

    def _load(self) -> Any:
        if self._session is not None:
            return self._session
        if self._path is None or not Path(self._path).is_file():
            raise ServiceUnavailableException()
        try:
            if self._integrity is not None:
                self._integrity.verify_file(self._path)
            import onnxruntime

            self._session = onnxruntime.InferenceSession(str(self._path), providers=["CPUExecutionProvider"])
        except Exception:  # noqa: BLE001
            raise ServiceUnavailableException() from None
        return self._session
