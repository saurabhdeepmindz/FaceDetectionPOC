"""
@file     libs/presence_gate/services/presence_gate_service.py
@module   Device API: presence gate
@description
  The presence gate: decides whether a frame is good enough to go on.
  In plain words: no face, too far, off centre, head turned, then a second face; the first rule that fires decides.
@author   Project team
@version  0.1.0
@lld      EPIC-API-04
@lld-file docs/modules/API/lld/EPIC-API-04/LLD-EPIC-API-04-presence-gate-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-04/pseudo-code/libs/presence_gate/services/presence_gate_service.py
@lld-synced v0.1
@status   built
@story    US-API04-001
@subtask  ST-API04-001-BE-13
@contract C-API04-01
"""

from libs.presence_gate.errors.face_off_center_exception import FaceOffCenterException
from libs.presence_gate.errors.gate_refusal_exception import GateRefusalException
from libs.presence_gate.errors.head_tilted_away_exception import HeadTiltedAwayException
from libs.presence_gate.errors.head_tilted_roll_exception import HeadTiltedRollException
from libs.presence_gate.errors.head_turned_away_exception import HeadTurnedAwayException
from libs.presence_gate.errors.multiple_foreground_faces_exception import MultipleForegroundFacesException
from libs.presence_gate.errors.no_face_exception import NoFaceException
from libs.presence_gate.errors.roaming_too_far_exception import RoamingTooFarException
from libs.presence_gate.models.frame_faces_model import FaceBox, FrameFaces
from libs.presence_gate.models.gate_limits_model import GateLimits
from libs.presence_gate.models.gate_result_model import GateFigures, GateResult
from libs.presence_gate.policies.gate_rules_policy import GateRulesPolicy
from libs.presence_gate.services.face_figures_service import FaceFiguresService

EXCEPTIONS: dict[str, type[GateRefusalException]] = {
    "NO_FACE": NoFaceException, "ROAMING_TOO_FAR": RoamingTooFarException, "FACE_OFF_CENTER": FaceOffCenterException,
    "HEAD_TURNED_AWAY": HeadTurnedAwayException, "HEAD_TILTED_AWAY": HeadTiltedAwayException, "HEAD_TILTED_ROLL": HeadTiltedRollException,
    "MULTIPLE_FOREGROUND_FACES": MultipleForegroundFacesException}


class PresenceGateService:
    """
    @class PresenceGateService
    @story US-API04-001
    @subtask ST-API04-001-BE-13
    @contract C-API04-01
    In plain words: `assess(frame, limits)` returns a `GateResult` and never raises for a refusal; `evaluate(frame, limits)` raises the exception of the code.
    It keeps nothing between calls and never decides a match or a spoof.
    @dependencies FaceFiguresService, GateRulesPolicy
    Class RTM: US-API04-001 | ST-API04-001-BE-13 | C-API04-01
    """

    def __init__(self, figures: FaceFiguresService | None = None, rules: GateRulesPolicy | None = None) -> None:
        self._figures, self._rules = figures or FaceFiguresService(), rules or GateRulesPolicy()

    def assess(self, frame: FrameFaces, limits: GateLimits) -> GateResult:
        """
        @method PresenceGateService.assess
        @story US-API04-001
        Faces below the detector confidence are not faces. The largest face is measured and the rules run in the order height, centre, pose, dominance.
        """
        faces = sorted((f for f in frame.faces if f.confidence >= limits.min_confidence), key=self._figures.area_of, reverse=True)
        if not faces:
            return GateResult(GateFigures(), "NO_FACE")
        main = faces[0]
        measured = self._figures.measure(main, frame, len(faces), 0)
        code = (self._rules.check_height(measured, main.height, limits) or self._rules.check_centre(measured, limits)
                or self._rules.check_pose(measured, limits) or self._dominance(faces, limits))
        ignored = len(faces) - 1
        return GateResult(self._figures.measure(main, frame, len(faces), 0 if code else ignored), code)

    def evaluate(self, frame: FrameFaces, limits: GateLimits) -> GateResult:
        """
        @method PresenceGateService.evaluate
        @story US-API04-001
        A refused frame raises the exception of its code, carrying the figures; a passed frame returns its result.
        """
        result = self.assess(frame, limits)
        if result.refused:
            raise EXCEPTIONS[result.code or "NO_FACE"](result.figures)
        return result

    def _dominance(self, faces: list[FaceBox], limits: GateLimits) -> str | None:
        """
        @method PresenceGateService._main_face
        @story US-API04-001
        Only with more than one face: the largest against the next.
        """
        if len(faces) < 2:
            return None
        return self._rules.check_dominance(self._figures.area_of(faces[0]), self._figures.area_of(faces[1]), limits)
