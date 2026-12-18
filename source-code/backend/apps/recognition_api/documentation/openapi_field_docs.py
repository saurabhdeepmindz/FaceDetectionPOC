"""
@file     apps/recognition_api/documentation/openapi_field_docs.py
@module   Device API: documentation
@description
  The plain-words meaning, the allowed values and a filled-in example for every field of the request bodies, and a ready example body for each call, put on the Swagger page.
  In plain words: the Swagger "Edit Value" box starts with a sensible body instead of null and "string", and each field says what to type; it changes no behaviour of any route.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  SW-2
"""
from typing import Any

PHOTO = "/9j/4AAQSkZJRgABAQAAAQABAAD..."  # the start of a JPEG written as base64; a real photo is a very long text
FRAMES = (("The photos of one burst, taken one after another from the camera: 2 to 5, each written as base64 text (never an address). "
           "Send frames or image. If both are sent, frames wins."), [PHOTO, PHOTO, PHOTO])
IMAGE = ("One photo as base64 text. Use it only when you do not send frames; leave it out otherwise.", PHOTO)
IR_IMAGE = ("An infrared photo from a second camera, as base64 text. Leave it out when there is no infrared camera.", PHOTO)
CHALLENGE_ID = ("The id of a one-time challenge (from POST /v1/sessions/challenge) when the photos were taken under it. 16 to 128 letters, digits, dash or underscore. Leave it out otherwise.", "Kf3x9Qz1Lm8Vb2Nc7Rt4Yh6Uj0Wd5Sa")
EXTERNAL_USER_ID = ("The employee id in your own system. 1 to 64 characters; starts with a letter or digit; then letters, digits and . _ : @ - only.", "E-001")
GROUP_ID = ("The site or gate group. 1 to 64 characters: letters, digits, dash or underscore (no spaces). Use the same text as at enrolment.", "site-1")
THRESHOLD = ("How sure the service must be to say yes, a number from 0 to 1 (written without quotes). Leave it out to keep the service's own level.", 0.6)

PHOTOS = {"frames": FRAMES, "image": IMAGE, "ir_image": IR_IMAGE, "challenge_id": CHALLENGE_ID}

FIELDS: dict[str, dict[str, tuple[str, Any]]] = {
    "EnrollRequest": {
        **PHOTOS, "external_user_id": EXTERNAL_USER_ID, "group_id": GROUP_ID,
        "full_name": ("The name as it should appear in lists. 1 to 200 characters of plain text.", "Person One"),
        "metadata": ("Extra details kept with the person: up to 20 entries; each name 1 to 40 characters; each value up to 200 characters; under 4000 bytes in all. Plain text only.", {"department": "Finance"}),
        "require_liveness": ("true forces the live-person check for this enrolment, false skips it; leave it out to follow the tenant's own setting. The word true or false, not text.", True),
    },
    "VerifyRequest": {**PHOTOS, "external_user_id": EXTERNAL_USER_ID, "group_id": GROUP_ID, "threshold": THRESHOLD},
    "IdentifyRequest": {
        **PHOTOS, "group_id": GROUP_ID, "threshold": THRESHOLD,
        "top_k": ("How many best matches to list in the answer, a whole number from 1 to 10 (without quotes). Leave it out to keep the service's own number.", 3),
    },
    "LivenessRequest": dict(PHOTOS),
    "InspectFrameRequest": {
        "image": ("One photo as base64 text. It is judged by the same rules as a real check and nothing is stored.", PHOTO),
        "mode": ("What the photo is for: verify (a later check, the usual case) or enroll (registering a person).", "verify"),
    },
    "ChallengeCompleteRequest": {
        **PHOTOS,
        "challenge_token": ("The token the service gave in the answer to the check that asked for a head turn. 16 to 128 letters, digits, dash or underscore. It works once and runs out after about 35 seconds.", "Kf3x9Qz1Lm8Vb2Nc7Rt4Yh6Uj0Wd5Sa"),
    },
}

# the body that Swagger puts in the "Edit Value" box (a real call needs real photos in place of the short text)
BODIES = {
    "/v1/faces/enroll": {"external_user_id": "E-001", "full_name": "Person One", "group_id": "site-1", "frames": [PHOTO, PHOTO, PHOTO]},
    "/v1/faces/verify": {"external_user_id": "E-001", "group_id": "site-1", "frames": [PHOTO, PHOTO, PHOTO]},
    "/v1/faces/identify": {"group_id": "site-1", "frames": [PHOTO, PHOTO, PHOTO]},
    "/v1/faces/liveness": {"frames": [PHOTO, PHOTO, PHOTO]},
    "/v1/faces/inspect-frame": {"image": PHOTO, "mode": "verify"},
    "/v1/faces/challenge-complete": {"challenge_token": "Kf3x9Qz1Lm8Vb2Nc7Rt4Yh6Uj0Wd5Sa", "frames": [PHOTO, PHOTO, PHOTO]},
}
NOTE = " In the box below, replace the short photo text with real photos written as base64 (see the customer testing sheet How to send a photo)."


def apply(spec: dict[str, Any]) -> dict[str, Any]:
    """Puts the field texts, the example values and the example bodies on the document (in place) and returns it."""
    schemas = spec.get("components", {}).get("schemas", {})
    for model, fields in FIELDS.items():
        properties = schemas.get(model, {}).get("properties", {})
        for name, (meaning, example) in fields.items():
            if name in properties:
                properties[name]["description"] = meaning
                properties[name]["examples"] = [example]
    for path, body in BODIES.items():
        operation = spec.get("paths", {}).get(path, {}).get("post")
        if operation is None or "requestBody" not in operation:
            continue
        operation["requestBody"]["content"]["application/json"]["example"] = body
        operation["description"] = str(operation.get("description", "")) + NOTE
    _challenge_and_erase(spec)
    return spec


def _challenge_and_erase(spec: dict[str, Any]) -> None:
    """The two calls whose input is in the address: the challenge (flash) and the erase (the person's id)."""
    texts = {
        ("/v1/sessions/challenge", "post", "flash"): "true adds a short flash of the screen as an extra test; false (the default) does not. Written after the address as ?flash=true. There is no body.",
        ("/v1/faces/{external_user_id}", "delete", "external_user_id"): "The employee id used at enrolment, in place of the braces in the address, for example /v1/faces/E-003.",
        ("/v1/faces/{external_user_id}", "delete", "group_id"): "Optional: only erase the person of this group.",
    }
    for (path, method, name), text in texts.items():
        operation = spec.get("paths", {}).get(path, {}).get(method)
        for parameter in (operation or {}).get("parameters", []):
            if parameter.get("name") == name:
                parameter["description"] = text
    erase = spec.get("paths", {}).get("/v1/faces/{external_user_id}", {}).get("delete")
    if erase is not None:
        erase.setdefault("summary", "Erase a person")
        erase.setdefault("description", "Removes the person and every face version of the tenant of the key. Needs a key with the erase permission; an ordinary key is refused with 403. There is no body.")
