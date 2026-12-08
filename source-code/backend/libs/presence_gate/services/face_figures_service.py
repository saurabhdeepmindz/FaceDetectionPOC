"""
@file     libs/presence_gate/services/face_figures_service.py
@module   Device API: presence gate
@description
  Measures a face in a frame.
  In plain words: height and centre offset in percent of the frame, area in pixels.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/services/face_figures_service.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-11
@contract C-API04-01
"""

from libs.presence_gate.models.frame_faces_model import FaceBox, FrameFaces
from libs.presence_gate.models.gate_result_model import GateFigures


class FaceFiguresService:
    """
    @class FaceFiguresService
    @story US-API04-001
    @subtask ST-API04-001-BE-11
    @contract C-API04-01
    In plain words: `area_of(face)`, `centre_offset_pct(face, frame)` (the larger of the sideways and up-down offset of the face centre from the frame centre, in percent of the frame width or height) and `measure(face, frame)`.
    @dependencies FaceBox, FrameFaces, GateFigures
    Class RTM: US-API04-001 | ST-API04-001-BE-11 | C-API04-01
    """

    def area_of(self, face: FaceBox) -> float:
        """
        @method FaceFiguresService.area_of
        @story US-API04-001
        """
        return face.area

    def centre_offset_pct(self, face: FaceBox, frame: FrameFaces) -> float:
        """
        @method FaceFiguresService.centre_offset_pct
        @story US-API04-001
        """
        sideways = abs(face.x + face.width / 2 - frame.width / 2) / frame.width
        up_down = abs(face.y + face.height / 2 - frame.height / 2) / frame.height
        return round(max(sideways, up_down) * 100, 2)

    def measure(self, face: FaceBox, frame: FrameFaces, faces_found: int = 1, ignored: int = 0) -> GateFigures:
        """
        @method FaceFiguresService.measure
        @story US-API04-001
        The figures of one face: height in percent of the frame height, centre offset, the three angles and the face counts.
        """
        return GateFigures(face_height_pct=round(face.height / frame.height * 100, 2), face_center_offset_pct=self.centre_offset_pct(face, frame),
                           yaw=face.yaw, pitch=face.pitch, roll=face.roll, faces_found=faces_found, background_faces_ignored=ignored)
