"""
@file     libs/common/enums/rejection_code_enum.py
@module   Platform security
@description
  The refusal reason codes of Annex D.5.
  In plain words: one name for every code a device can be refused with; `from_text` turns a text into a code or None.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/common/enums/rejection_code_enum.py
@lld-synced v0.1
@status   built
@story    US-API01-002
@subtask  ST-API01-002-BE-01
@contract C-API01-01
"""

from enum import StrEnum


# R126/R127: the refusals that say where the face stood (too far, off centre, head turned or tilted); the dashboards count them as "roaming filtered".
ROAMING_CODES = ("ROAMING_TOO_FAR", "FACE_OFF_CENTER", "HEAD_TURNED_AWAY", "HEAD_TILTED_AWAY", "HEAD_TILTED_ROLL")


class RejectionCode(StrEnum):
    """
    @class RejectionCode
    @story US-API01-002
    @subtask ST-API01-002-BE-01
    @contract C-API01-01
    In plain words: the codes of the reply policy as an enum; `RejectionCode.from_text("NO_FACE")` is the member, anything else (other case, spaces, unknown) is None.
    @dependencies none
    Class RTM: US-API01-002 | ST-API01-002-BE-01 | C-API01-01
    """

    INVALID_IMAGE = "INVALID_IMAGE"
    NO_FACE = "NO_FACE"
    MULTIPLE_FACES = "MULTIPLE_FACES"
    MULTIPLE_FOREGROUND_FACES = "MULTIPLE_FOREGROUND_FACES"
    ROAMING_TOO_FAR = "ROAMING_TOO_FAR"
    FACE_OFF_CENTER = "FACE_OFF_CENTER"
    HEAD_TURNED_AWAY = "HEAD_TURNED_AWAY"
    HEAD_TILTED_AWAY = "HEAD_TILTED_AWAY"
    HEAD_TILTED_ROLL = "HEAD_TILTED_ROLL"
    TOO_BLURRY = "TOO_BLURRY"
    TOO_DARK = "TOO_DARK"
    TOO_BRIGHT = "TOO_BRIGHT"
    INVALID_OR_REPLAYED_CHALLENGE = "INVALID_OR_REPLAYED_CHALLENGE"
    STATIC_REPLAY_DETECTED = "STATIC_REPLAY_DETECTED"
    SPOOF_DETECTED_PASSIVE_PAD = "SPOOF_DETECTED_PASSIVE_PAD"
    SPOOF_DETECTED_MULTI_FRAME_PAD = "SPOOF_DETECTED_MULTI_FRAME_PAD"
    PLANAR_MOTION_SPOOF_DETECTED = "PLANAR_MOTION_SPOOF_DETECTED"
    BORDERLINE_LOW_MOTION_SPOOF = "BORDERLINE_LOW_MOTION_SPOOF"
    SCREEN_GLARE_SPOOF_SUSPECTED = "SCREEN_GLARE_SPOOF_SUSPECTED"
    IR_NO_LIVE_FACE = "IR_NO_LIVE_FACE"
    IR_FLAT_SURFACE_SPOOF = "IR_FLAT_SURFACE_SPOOF"
    USER_NOT_ENROLLED = "USER_NOT_ENROLLED"
    DUPLICATE_FACE_DETECTED = "DUPLICATE_FACE_DETECTED"
    HEAD_TURN_CHALLENGE_REQUIRED = "HEAD_TURN_CHALLENGE_REQUIRED"
    HEAD_TURN_CHALLENGE_FAILED = "HEAD_TURN_CHALLENGE_FAILED"

    @classmethod
    def from_text(cls, text: object) -> "RejectionCode | None":
        """
        @method RejectionCode.from_text
        @story US-API01-002
        Exact match only; a value that is not text gives None.
        """
        return cls._value2member_map_.get(text) if isinstance(text, str) else None  # type: ignore[return-value]
