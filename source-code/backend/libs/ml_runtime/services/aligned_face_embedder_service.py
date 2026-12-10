"""
@file     libs/ml_runtime/services/aligned_face_embedder_service.py
@module   Device API: enrolment
@description
  Makes the face template from a whole picture: finds the main face, straightens it to the standard 112 by 112 crop, then runs the recogniser.
  In plain words: the recogniser needs a straightened face crop, not a whole photo; this does the finding and straightening first.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@pseudo-source none (R78)
@lld-synced v0.1
@status   built
@story    US-API01-004, US-API03-002
@subtask  ST-API01-004-BE-02
"""
from typing import Any

from libs.common import InvalidRequestException
from libs.ml_runtime.ports.face_detector_port import FaceDetectorPort
from libs.ml_runtime.ports.face_embedder_port import FaceEmbedding
from libs.ml_runtime.ports.image_decoder_port import DecodedImage
from libs.ml_runtime.services.auraface_embedder_service import SIDE

# The five reference points of a 112 by 112 face (left eye, right eye, nose tip, left and right mouth corner), as the recogniser was trained.
TEMPLATE = ((38.2946, 51.6963), (73.5318, 51.5014), (56.0252, 71.7366), (41.5493, 92.3655), (70.7299, 92.2041))


class AlignedFaceEmbedderService:
    """
    @class AlignedFaceEmbedderService
    @story US-API01-004
    @subtask ST-API01-004-BE-02
    In plain words: `embed(image)` detects the largest face, aligns it by its five landmarks and returns the recogniser's template. A picture with no face
    (or a face without landmarks) is refused as an invalid request; the gate normally stops such a picture earlier.
    @dependencies FaceDetectorPort, an embedder with `embed(DecodedImage)`, opencv (loaded on first use)
    Class RTM: US-API01-004 | ST-API01-004-BE-02 | no contract
    """

    def __init__(self, detector: FaceDetectorPort, embedder: Any, cv2_module: Any = None) -> None:
        self._detector, self._embedder, self._cv2 = detector, embedder, cv2_module

    def embed(self, image: DecodedImage) -> FaceEmbedding:
        """
        @method AlignedFaceEmbedderService.embed
        @story US-API01-004
        """
        faces = [f for f in self._detector.detect(image) if len(f.landmarks) == 5]
        if not faces:
            raise InvalidRequestException([("frames", "no_face")])
        main = max(faces, key=lambda f: f.width * f.height)
        return self._embedder.embed(DecodedImage(SIDE, SIDE, self.align(image, main.landmarks)))

    def align(self, image: DecodedImage, landmarks: tuple[tuple[float, float], ...]) -> Any:
        """The 112 by 112 crop of the face: a similarity transform (turn, scale, shift) from the landmarks to the reference points."""
        import numpy

        cv2 = self._cv2
        if cv2 is None:
            import cv2  # noqa: PLC0415
        matrix, _ = cv2.estimateAffinePartial2D(numpy.array(landmarks, dtype=numpy.float32), numpy.array(TEMPLATE, dtype=numpy.float32), method=cv2.LMEDS)
        if matrix is None:
            raise InvalidRequestException([("frames", "no_face")])
        return cv2.warpAffine(numpy.asarray(image.pixels), matrix, (SIDE, SIDE), borderValue=0)
