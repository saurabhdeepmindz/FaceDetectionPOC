"""
@file     libs/presence_gate/services/frame_analysis_service.py
@module   Device API: presence gate
@description
  Turns a picture into the faces of a frame.
  In plain words: decode, detect faces, estimate each head; any model failure is 503, never a pass.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/services/frame_analysis_service.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-14
@contract C-API04-01
"""

from typing import Any

from libs.ml_runtime import FaceDetectorPort, HeadPosePort, ImageDecoderPort, ModelIntegrityException
from libs.presence_gate.errors.gate_model_unavailable_exception import GateModelUnavailableException
from libs.presence_gate.models.frame_faces_model import FaceBox, FrameFaces

MODEL_FAILURES = (OSError, RuntimeError, ValueError, ModelIntegrityException)


class FrameAnalysisService:
    """
    @class FrameAnalysisService
    @story US-API04-001
    @subtask ST-API04-001-BE-14
    @contract C-API04-01
    @owasp A08 AC-SEC-API-04-08
    In plain words: `analyse(data)` returns `FrameFaces`. A bad picture raises INVALID_IMAGE (400); a failing port or a checksum mismatch raises `GateModelUnavailableException` (503).
    @dependencies ImageDecoderPort, FaceDetectorPort, HeadPosePort, ModelIntegrityService
    Class RTM: US-API04-001 | ST-API04-001-BE-14 | C-API04-01 | A08 AC-SEC-API-04-08
    """

    def __init__(self, decoder: ImageDecoderPort, detector: FaceDetectorPort, pose: HeadPosePort, integrity: Any = None) -> None:
        self._decoder, self._detector, self._pose, self._integrity = decoder, detector, pose, integrity

    def analyse(self, data: bytes) -> FrameFaces:
        """
        @method FrameAnalysisService.analyse
        @story US-API04-001
        @owasp A08 AC-SEC-API-04-08
        """
        image = self._decoder.decode(data)
        try:
            if self._integrity is not None:
                self._integrity.verify_all()
            found = self._detector.detect(image)
            faces = []
            for face in found:
                pose = self._pose.estimate(image, face)
                faces.append(FaceBox(face.x, face.y, face.width, face.height, face.confidence, pose.yaw, pose.pitch, pose.roll))
        except MODEL_FAILURES:
            raise GateModelUnavailableException() from None
        return FrameFaces(image.width, image.height, tuple(faces))
