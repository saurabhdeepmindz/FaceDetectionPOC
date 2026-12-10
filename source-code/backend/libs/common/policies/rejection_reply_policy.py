"""
@file     libs/common/policies/rejection_reply_policy.py
@module   Device API: refusal replies
@description
  The one place that turns a refusal code into a short message and a hint for the person (the list of Annex D.5).
  In plain words: a refusal never carries a threshold, a model name or an internal limit; only the code, a short message and a hint.
@author   Project team
@version  0.1.0
@lld      EPIC-API-01
@lld-file docs/modules/API/lld/EPIC-API-01/LLD-EPIC-API-01-enrolment-api-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-01/pseudo-code/libs/common/policies/rejection_reply_policy.py
@lld-synced v0.1
@status   built
@story    US-API03-003
@subtask  ST-API03-003-BE-06
@owasp   A05 AC-SEC-API-03-17
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class RejectionReply:
    """The text a person sees for a refusal code."""

    code: str
    message: str
    hint: str


_LIVE = "Please show a live face."
_REPLIES = {
    "INVALID_IMAGE": ("The image could not be read.", "Retake the photo."),
    "NO_FACE": ("No face was found.", "Stand in front of the camera."),
    "MULTIPLE_FACES": ("More than one face was found.", "One person only."),
    "MULTIPLE_FOREGROUND_FACES": ("Two people are equally close.", "Approach one at a time."),
    "ROAMING_TOO_FAR": ("The face is too small in the frame.", "Step closer."),
    "FACE_OFF_CENTER": ("The face is outside the centre zone.", "Centre your face."),
    "HEAD_TURNED_AWAY": ("The head is turned away.", "Look at the camera."),
    "HEAD_TILTED_AWAY": ("The head is tilted up or down.", "Look at the camera."),
    "HEAD_TILTED_ROLL": ("The head is tilted sideways.", "Look at the camera."),
    "TOO_BLURRY": ("The photo is blurred.", "Retake the photo."),
    "TOO_DARK": ("The photo is too dark.", "Retake the photo."),
    "TOO_BRIGHT": ("The photo is too bright.", "Retake the photo."),
    "INVALID_OR_REPLAYED_CHALLENGE": ("The challenge is unknown, expired or already used.", "Start again."),
    "STATIC_REPLAY_DETECTED": ("The frames look frozen or repeated.", _LIVE),
    "SPOOF_DETECTED_PASSIVE_PAD": ("A live face could not be confirmed.", _LIVE),
    "SPOOF_DETECTED_MULTI_FRAME_PAD": ("A live face could not be confirmed.", _LIVE),
    "PLANAR_MOTION_SPOOF_DETECTED": ("A live face could not be confirmed.", _LIVE),
    "BORDERLINE_LOW_MOTION_SPOOF": ("A live face could not be confirmed.", "Please try again."),
    "SCREEN_GLARE_SPOOF_SUSPECTED": ("A live face could not be confirmed.", "Please try again."),
    "IR_NO_LIVE_FACE": ("A live face could not be confirmed.", _LIVE),
    "IR_FLAT_SURFACE_SPOOF": ("A live face could not be confirmed.", _LIVE),
    "USER_NOT_ENROLLED": ("This person is not enrolled.", "Contact the administrator."),
    "HEAD_TURN_CHALLENGE_REQUIRED": ("A short turn of the head is needed to confirm a live face.", "Turn your head slightly as asked and send a new capture."),
    "HEAD_TURN_CHALLENGE_FAILED": ("A live face could not be confirmed.", _LIVE),
    "DUPLICATE_FACE_DETECTED": ("This face is already enrolled under another ID.", "Contact the administrator."),
}
GENERIC = ("The check could not be completed.", "Please try again.")


class RejectionReplyPolicy:
    """
    @class RejectionReplyPolicy
    @story US-API03-003
    @subtask ST-API03-003-BE-06
    @owasp A05 AC-SEC-API-03-17
    In plain words: `reply_for(code)` returns a `RejectionReply`; an unknown code gets the generic text. The texts of the spoof codes are
    deliberately alike, so the reply does not teach which rule fired. (EPIC-API-05 owns the final list; this is the Annex D.5 stand-in.)
    @dependencies none
    Class RTM: US-API03-003 | ST-API03-003-BE-06 | no contract | A05 AC-SEC-API-03-17
    """

    def reply_for(self, code: str) -> RejectionReply:
        """
        @method RejectionReplyPolicy.reply_for
        @story US-API03-003
        """
        message, hint = _REPLIES.get(code, GENERIC)
        return RejectionReply(code=code, message=message, hint=hint)

    def known(self, code: str) -> bool:
        return code in _REPLIES
