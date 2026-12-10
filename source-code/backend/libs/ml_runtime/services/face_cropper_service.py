"""
@file     libs/ml_runtime/services/face_cropper_service.py
@module   Device API: recognition
@description
  Cuts every detected face out of one picture, with a margin, and returns each as a small JPEG plus its box as shares of the picture.
  In plain words: `crops(image, faces, margin)` turns a group photo into one separate picture per face, largest face first, so each face can go through the normal check on its own. Only OpenCV is needed, and only for the encoding.
@author   Project team
@version  0.1.0
@lld      EPIC-API-02
@lld-file docs/modules/API/lld/EPIC-API-02/LLD-EPIC-API-02-recognition-api-v0.2.md
@pseudo-source none (R112)
@lld-synced v0.2
@status   built
@story    US-API02-019
@subtask  ST-API02-019-BE-01
"""
from dataclasses import dataclass
from typing import Any

from libs.common import ServiceUnavailableException
from libs.ml_runtime.ports.face_detector_port import DetectedFace
from libs.ml_runtime.ports.image_decoder_port import DecodedImage

MIN_SIDE = 24  # a box smaller than this (pixels) is noise, not a face to check


@dataclass(frozen=True)
class FaceCrop:
    """One face of a group photo: the JPEG bytes of the crop and the box as shares of the picture (0 to 1)."""

    jpeg: bytes
    left: float
    top: float
    width: float
    height: float


class FaceCropperService:
    """
    @class FaceCropperService
    @story US-API02-019
    @subtask ST-API02-019-BE-01
    In plain words: `crops(image, faces, margin)` returns a `FaceCrop` for each usable face, biggest first. A face under 24 pixels, or one with no area inside the picture, is left out. The crop is the box
    widened by `margin` on every side and kept inside the picture. The pixels stay in memory; nothing is written.
    @dependencies numpy, cv2 (encoding)
    Class RTM: US-API02-019 | ST-API02-019-BE-01 | no contract
    """

    def crops(self, image: DecodedImage, faces: list[DetectedFace], margin: float = 0.3, quality: int = 92) -> list[FaceCrop]:
        """
        @method FaceCropperService.crops
        @story US-API02-019
        """
        try:
            import cv2
        except ImportError:
            raise ServiceUnavailableException() from None
        pixels: Any = image.pixels
        height, width = pixels.shape[:2]
        out: list[FaceCrop] = []
        for face in sorted(faces, key=lambda f: -(f.width * f.height)):
            if min(face.width, face.height) < MIN_SIDE:
                continue
            pad_x, pad_y = face.width * margin, face.height * margin
            left, top = max(0, int(face.x - pad_x)), max(0, int(face.y - pad_y))
            right, bottom = min(width, int(face.x + face.width + pad_x)), min(height, int(face.y + face.height + pad_y))
            if right - left < MIN_SIDE or bottom - top < MIN_SIDE:
                continue
            ok, jpeg = cv2.imencode(".jpg", pixels[top:bottom, left:right], [cv2.IMWRITE_JPEG_QUALITY, quality])
            if ok:
                out.append(FaceCrop(jpeg.tobytes(), round(max(0.0, face.x) / width, 4), round(max(0.0, face.y) / height, 4),
                                    round(min(face.width, width) / width, 4), round(min(face.height, height) / height, 4)))
        return out
