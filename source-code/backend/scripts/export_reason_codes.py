"""
@file     scripts/export_reason_codes.py
@module   API documentation
@description
  Writes the reason code reference of the device API (REASON-CODES.md) from the code: the photo refusal codes with their message and hint, and the platform codes with their HTTP status.
  In plain words: the list the integrators read is made from the same classes the API uses, so it cannot drift from the API.
@author   Deepmindz
@version  0.1.0
@lld      EPIC-API-05
@lld-synced v0.1
@status   built
@story    US-API05-001
@subtask  ST-API05-001-BE-09

Usage: python -m scripts.export_reason_codes [output folder]   (default: ../../Docs/integration from backend/)
"""
import sys
from pathlib import Path

from libs.cache.errors.rate_limited_exception import RateLimitedException
from libs.common import (
    ForbiddenException,
    InvalidRequestException,
    PayloadTooLargeException,
    RejectionReplyPolicy,
    ServiceUnavailableException,
    UnauthorizedException,
)
from libs.common.enums.rejection_code_enum import RejectionCode
from libs.recognition import UserNotEnrolledException
from libs.tenants import AllowanceExceededException, FeatureNotEnabledException, TenantSuspendedException

# What the terminal or the calling program should do. One line per photo refusal code.
ACTION = {
    "INVALID_IMAGE": "Send plain base64 of a JPEG or PNG; send frames of the same size; send again with a fresh capture.",
    "NO_FACE": "Ask the person to stand in front of the camera, then capture again.",
    "MULTIPLE_FACES": "Ask for one person only in the frame, then capture again.",
    "MULTIPLE_FOREGROUND_FACES": "Ask the people to approach one at a time.",
    "ROAMING_TOO_FAR": "Ask the person to step closer, then capture again.",
    "FACE_OFF_CENTER": "Ask the person to centre the face.",
    "HEAD_TURNED_AWAY": "Ask the person to look at the camera.",
    "HEAD_TILTED_AWAY": "Ask the person to look straight at the camera (not up or down).",
    "HEAD_TILTED_ROLL": "Ask the person to hold the head level.",
    "TOO_BLURRY": "Capture again; check focus and movement.",
    "TOO_DARK": "Capture again with more light on the face.",
    "TOO_BRIGHT": "Capture again with less light or no light behind or on the face.",
    "INVALID_OR_REPLAYED_CHALLENGE": "Ask for a new challenge (`POST /v1/sessions/challenge`) and send the capture again.",
    "STATIC_REPLAY_DETECTED": "Capture again with a live person; do not retry in a loop.",
    "SPOOF_DETECTED_PASSIVE_PAD": "Capture again with a live person; do not retry in a loop.",
    "SPOOF_DETECTED_MULTI_FRAME_PAD": "Capture again with a live person; do not retry in a loop.",
    "PLANAR_MOTION_SPOOF_DETECTED": "Capture again with a live person; do not retry in a loop.",
    "BORDERLINE_LOW_MOTION_SPOOF": "Capture again; this may be a live person who did not move.",
    "SCREEN_GLARE_SPOOF_SUSPECTED": "Capture again away from screens and glare.",
    "IR_NO_LIVE_FACE": "Capture again with a live person (infrared option).",
    "IR_FLAT_SURFACE_SPOOF": "Capture again with a live person (infrared option).",
    "USER_NOT_ENROLLED": "The person has no face on file in this group: enrol first, or send the person to the administrator.",
    "HEAD_TURN_CHALLENGE_REQUIRED": "Not a spoof refusal: show the person the instruction in `error.details`, capture 2 to 5 photos while the head turns, and send them with the token to `POST /v1/faces/challenge-complete` within the time given. Do not send the same token twice.",
    "HEAD_TURN_CHALLENGE_FAILED": "Capture again with a live person; do not retry in a loop.",
    "DUPLICATE_FACE_DETECTED": "The face is already on file for another employee of this tenant: do not enrol it again; send the case to the administrator.",
}
PHOTO_STATUS = {"INVALID_IMAGE": 400}
# The platform codes: (code, class, where it comes from, what to do).
PLATFORM = (
    (InvalidRequestException, "The body, a header or a field is not valid. The reply names each field.", "Fix the request; do not retry unchanged."),
    (UnauthorizedException, "No key, or an unknown, revoked or malformed key. The same reply for every case.", "Check the key; ask the tenant Administrator for a new one."),
    (ForbiddenException, "The key has no right for this call (the scope is missing).", "Use a key with the scope the call needs (`enroll` or `recognize`)."),
    (TenantSuspendedException, "The tenant is suspended or offboarded. The same reply for both.", "Contact the platform owner."),
    (FeatureNotEnabledException, "A capability of the tenant is off (for example the standalone live-person check).", "Ask the platform owner to switch the capability on."),
    (PayloadTooLargeException, "The body or a picture is too large (a picture is at most 12 MB).", "Send a smaller picture (the longest side is reduced to 1280 pixels anyway)."),
    (RateLimitedException, "Too many calls for this key. The reply carries `Retry-After`.", "Wait for `Retry-After` seconds; use back-off, do not retry at once."),
    (AllowanceExceededException, "The tenant's monthly allowance is used up.", "Contact the tenant Administrator or the platform owner."),
    (ServiceUnavailableException, "A service the call needs is not available (for example a model file).", "Retry after a short wait; the check was not done."),
    (UserNotEnrolledException, "Verify was asked for a person with no face on file.", "Enrol the person first."),
)


def render() -> str:
    """The text of REASON-CODES.md."""
    policy = RejectionReplyPolicy()
    lines = [
        "# FaceDetectAPI reason codes",
        "",
        "Made from the code by `scripts/export_reason_codes.py`; do not edit by hand. Every failed call answers with this body (the same shape on every route):",
        "",
        '```json\n{"request_id": "…", "outcome": "error", "data": null, "error": {"code": "TOO_BLURRY", "message": "The photo is blurred.", "hint": "Retake the photo."}}\n```',
        "",
        "A photo that is refused by the quality gate or the live-person check is **HTTP 422** (the figure below is 400 for `INVALID_IMAGE`). A person who is not matched is **not** an error: it is HTTP 200 with `matched: false`.",
        "",
        "## Photo refusals (the person can fix these)",
        "",
        "| Code | HTTP | Message the person may see | Hint | What the program should do |",
        "|---|---|---|---|---|",
    ]
    for member in RejectionCode:
        reply = policy.reply_for(member.value)
        status = PHOTO_STATUS.get(member.value, 422)
        lines.append(f"| `{member.value}` | {status} | {reply.message} | {reply.hint} | {ACTION[member.value]} |")
    lines += ["", "The messages of the spoof codes are deliberately alike, so a reply does not teach which rule fired.", "", "## Platform codes", "", "| Code | HTTP | Meaning | What the program should do |", "|---|---|---|---|"]
    for cls, meaning, action in PLATFORM:
        lines.append(f"| `{cls.code}` | {cls.http_status} | {meaning} | {action} |")
    lines += ["", "Calls that return a list or counters also send `X-RateLimit-Limit` and `X-RateLimit-Remaining` on every answer.", ""]
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    folder = Path(argv[1] if len(argv) > 1 else "../../Docs/integration")
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "REASON-CODES.md"
    path.write_text(render(), encoding="utf-8")
    print("wrote", path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
