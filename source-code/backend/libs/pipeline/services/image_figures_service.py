"""
@file     libs/pipeline/services/image_figures_service.py
@module   Device API: presence gate
@description
  Measures one picture for the gate: its faces (size, position, head angles), its sharpness and its brightness.
  In plain words: asks the detector for the faces, the pose reader for the angles, and measures sharpness (edge strength) and brightness itself.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@pseudo-source none (R78)
@lld-synced v0.1
@status   built
@story    US-API01-002, US-API04-001
@subtask  ST-API01-002-BE-14
"""
from typing import Any

from libs.ml_runtime import DecodedImage, FaceDetectorPort, HeadPosePort
from libs.pipeline.ports.image_figures_port import FaceFigure, ImageFigures


class ImageFiguresService:
    """
    @class ImageFiguresService
    @story US-API01-002
    @subtask ST-API01-002-BE-14
    In plain words: `measure(image)` returns the ImageFigures the gate judges: per face the height in percent and pixels, the centre offset (the larger of the
    sideways and up-down offset in percent of width or height) and the angles; for the picture the sharpness (variance of the Laplacian of the grey picture) and the
    brightness (mean of the grey picture, 0 to 255).
    @dependencies FaceDetectorPort, HeadPosePort, a picture-stats object with `stats(image) -> (sharpness, brightness)`
    Class RTM: US-API01-002 | ST-API01-002-BE-14 | no contract
    """

    def __init__(self, detector: FaceDetectorPort, pose: HeadPosePort, stats: Any) -> None:
        self._detector, self._pose, self._stats = detector, pose, stats

    def measure(self, image: DecodedImage) -> ImageFigures:
        """
        @method ImageFiguresService.measure
        @story US-API01-002
        """
        height, width = image.height, image.width
        sharpness, brightness = self._stats.stats(image)
        faces = []
        for face in self._detector.detect(image):
            pose = self._pose.estimate(image, face)
            sideways = abs(face.x + face.width / 2 - width / 2) / width * 100
            updown = abs(face.y + face.height / 2 - height / 2) / height * 100
            faces.append(FaceFigure(height_pct=round(face.height / height * 100, 2), height_px=float(face.height), center_offset_pct=round(max(sideways, updown), 2),
                                    yaw=pose.yaw, pitch=pose.pitch, roll=pose.roll))
        return ImageFigures(faces=tuple(faces), sharpness=round(sharpness, 2), brightness=round(brightness, 2))
