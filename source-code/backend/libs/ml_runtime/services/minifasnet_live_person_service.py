

from pathlib import Path
from typing import Any

from libs.common import ServiceUnavailableException
from libs.ml_runtime.ports.image_decoder_port import DecodedImage
from libs.ml_runtime.ports.live_person_model_port import ModelScore

SIDE = 80
REAL_CLASS = 1  # the models answer spoof, real, spoof (two kinds)


class MiniFasNetLivePersonService:
    """
    @class MiniFasNetLivePersonService
    @story US-API03-002
    @subtask ST-API03-002-BE-08
    In plain words: `score(image)` runs the two MiniFASNet models (two crop sizes) on one photo and returns the mean real probability and whether the summed answer says real.
    Each model file is checked against the manifest before it is loaded; any failure to load fails closed (503).
    @dependencies onnxruntime (first use), numpy, ModelIntegrityService
    Class RTM: US-API03-002 | ST-API03-002-BE-08 | no contract
    """

    def __init__(self, paths: tuple[str | Path, str | Path] | None = None, integrity: Any = None, sessions: tuple[Any, Any] | None = None) -> None:
        self._paths, self._integrity, self._sessions = paths, integrity, sessions

    def warm_up(self) -> None:
        """Loads both models and runs each once on a blank input, so the first real call is not slow."""
        import numpy

        for session in self._load_pair():
            session.run(None, {session.get_inputs()[0].name: numpy.zeros((1, 3, SIDE, SIDE), dtype=numpy.float32)})

    def score(self, image: DecodedImage) -> ModelScore:
        """
        @method MiniFasNetLivePersonService.score
        @story US-API03-002
        """
        import numpy

        pixels = numpy.asarray(image.pixels)
        if pixels.ndim != 3 or pixels.shape[2] != 3 or 0 in pixels.shape[:2]:
            raise ValueError("a colour picture is needed")
        rows = numpy.linspace(0, pixels.shape[0] - 1, SIDE).astype(int)
        cols = numpy.linspace(0, pixels.shape[1] - 1, SIDE).astype(int)
        blob = pixels[rows][:, cols].astype(numpy.float32).transpose(2, 0, 1)[None]
        chances = [self._real_chances(session, blob) for session in self._load_pair()]
        total = numpy.sum(chances, axis=0)
        return ModelScore(real_score=float(total[REAL_CLASS] / len(chances)), labelled_real=int(numpy.argmax(total)) == REAL_CLASS)

    @staticmethod
    def _real_chances(session: Any, blob: Any) -> Any:
        import numpy

        logits = numpy.asarray(session.run(None, {session.get_inputs()[0].name: blob})[0], dtype=numpy.float64).reshape(-1)
        if logits.shape != (3,) or not numpy.isfinite(logits).all():
            raise ValueError("the model gave an answer of the wrong shape")
        exp = numpy.exp(logits - logits.max())
        return exp / exp.sum()

    def _load_pair(self) -> tuple[Any, Any]:
        """
        @method MiniFasNetLivePersonService._load_pair
        @story US-API03-002
        Both sessions, loaded once; a missing file, a failed manifest check or a failed load is a 503.
        """
        if self._sessions is not None:
            return self._sessions
        if not self._paths or not all(Path(p).is_file() for p in self._paths):
            raise ServiceUnavailableException()
        try:
            import onnxruntime

            for path in self._paths:
                if self._integrity is not None:
                    self._integrity.verify_file(path)
            self._sessions = tuple(onnxruntime.InferenceSession(str(p), providers=["CPUExecutionProvider"]) for p in self._paths)
        except Exception:  # noqa: BLE001
            raise ServiceUnavailableException() from None
        return self._sessions
