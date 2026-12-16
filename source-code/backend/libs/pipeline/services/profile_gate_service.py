"""
@file     libs/pipeline/services/profile_gate_service.py
@module   Device API: enrolment
@description
  The enrolment gate: judges each photo against a gate profile and picks the best one.
  In plain words: a photo must show one clear, bright, centred, frontal face; the first problem found names the refusal code.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/pipeline/services/profile_gate_service.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-14
"""
from libs.common import RejectionReplyPolicy
from libs.ml_runtime import DecodedImage
from libs.pipeline.ports.image_figures_port import FaceFigure, ImageFigures, ImageFiguresPort
from libs.pipeline.ports.presence_gate_port import GateProfile, GateVerdict


class ProfileGateService:
    """
    @class ProfileGateService
    @story US-API01-002
    @subtask ST-API01-002-BE-14
    @contract C-API01-01
    In plain words: `assess(images, profile)` measures every photo and checks, in this order: a face is there (NO_FACE), no second face of
    `max_second_face_pct` or more (MULTIPLE_FACES), the face is tall enough in percent and pixels (ROAMING_TOO_FAR), centred (FACE_OFF_CENTER),
    not turned, tilted or rolled too far (HEAD_TURNED_AWAY, HEAD_TILTED_AWAY, HEAD_TILTED_ROLL), sharp enough (TOO_BLURRY), not too dark (TOO_DARK)
    and not too bright (TOO_BRIGHT). The photos that pass compete on sharpness; the sharpest is the best. If none passes, the verdict is the refusal of the first photo, with that photo's figures (the guidance call shows them).
    @dependencies ImageFiguresPort, RejectionReplyPolicy
    Class RTM: US-API01-002 | ST-API01-002-BE-14 | C-API01-01
    """

    def __init__(self, figures: ImageFiguresPort, replies: RejectionReplyPolicy | None = None) -> None:
        self._figures, self._replies = figures, replies or RejectionReplyPolicy()

    def assess(self, images: list[DecodedImage], profile: GateProfile) -> GateVerdict:
        """
        @method ProfileGateService.assess
        @story US-API01-002
        """
        if not images:
            return self._refuse("NO_FACE")
        judged = [self._judge(self._figures.measure(image), profile) for image in images]
        passing = [(index, seen) for index, (code, seen) in enumerate(judged) if code is None]
        if not passing:
            code, (face, seen) = judged[0]
            return self._refuse(code or "NO_FACE", self._report(face, len(seen.faces)))
        best = max(passing, key=lambda item: item[1][1].sharpness)
        index, (face, figures) = best[0], best[1]
        return GateVerdict(True, best_index=index, figures=self._report(face, len(figures.faces)))

    def _judge(self, figures: ImageFigures, profile: GateProfile) -> tuple[str | None, tuple[FaceFigure | None, ImageFigures]]:
        if not figures.faces:
            return "NO_FACE", (None, figures)
        ranked = sorted(figures.faces, key=lambda f: f.height_pct, reverse=True)
        main = ranked[0]
        code = self._first_problem(main, ranked[1:], figures, profile)
        return code, (main, figures)

    @staticmethod
    def _first_problem(main: FaceFigure, others: list[FaceFigure], figures: ImageFigures, profile: GateProfile) -> str | None:
        checks = (
            (any(f.height_pct >= profile.max_second_face_pct for f in others), "MULTIPLE_FACES"),
            (main.height_pct < profile.min_face_height_pct or main.height_px < profile.min_face_height_px, "ROAMING_TOO_FAR"),
            (main.center_offset_pct > profile.max_center_offset_pct, "FACE_OFF_CENTER"),
            (abs(main.yaw) > profile.max_yaw, "HEAD_TURNED_AWAY"),
            (abs(main.pitch) > profile.max_pitch, "HEAD_TILTED_AWAY"),
            (abs(main.roll) > profile.max_roll, "HEAD_TILTED_ROLL"),
            (figures.sharpness < profile.min_sharpness, "TOO_BLURRY"),
            (figures.brightness < profile.min_brightness, "TOO_DARK"),
            (figures.brightness > profile.max_brightness, "TOO_BRIGHT"),
        )
        return next((code for failed, code in checks if failed), None)

    def _refuse(self, code: str, figures: dict | None = None) -> GateVerdict:
        reply = self._replies.reply_for(code)
        return GateVerdict(False, reply.code, reply.message, reply.hint, figures=figures or {})

    @staticmethod
    def _report(main: FaceFigure | None, faces_found: int) -> dict:
        main = main or FaceFigure(0.0, 0.0, 0.0)
        return {"face_height_pct": main.height_pct, "face_center_offset_pct": main.center_offset_pct, "yaw": main.yaw, "pitch": main.pitch,
                "roll": main.roll, "faces_found": faces_found, "background_faces_ignored": max(0, faces_found - 1)}
