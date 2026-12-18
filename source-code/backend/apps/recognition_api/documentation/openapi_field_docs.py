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
FRAMES = (("The photos of one burst, taken one after another from the camera: 2 to 5, each written as base64 text (never an address); make the text with img2b64.py. "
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
COMMANDS = {
    "/v1/faces/enroll": 'python img2b64.py --body enroll --user E-001 --name "Person One" --group site-1 p1_a.jpg p1_b.jpg p1_c.jpg',
    "/v1/faces/verify": "python img2b64.py --body verify --user E-001 --group site-1 b1.jpg b2.jpg b3.jpg",
    "/v1/faces/identify": "python img2b64.py --body identify --group site-1 c1.jpg c2.jpg c3.jpg",
    "/v1/faces/liveness": "python img2b64.py --body liveness d1.jpg d2.jpg d3.jpg",
    "/v1/faces/inspect-frame": "python img2b64.py --body inspect --mode verify e1.jpg",
    "/v1/faces/challenge-complete": "python img2b64.py --body complete --token <challenge_token> t1.jpg t2.jpg t3.jpg",
}
NOTE = ("**UTILITY TO RUN FIRST: `img2b64.py`** (customer testing pack). 1) Put your photos (JPG or PNG) in the folder `photos`. "
        "2) Run: `{command}`. 3) Open the file it writes, `base64/<call>-body.json`, copy all its text and paste it into **Edit Value** below "
        "(or send it with curl: `--data @base64/<call>-body.json`). The photo text in the example box is only a placeholder. "
        "**Paths:** photos IN `photos` (or `--photos <folder>`); files OUT `base64` (or `--out <folder>`). "
        "To get one photo as base64 text only: `python img2b64.py a.jpg` (text in `base64/a.jpg.b64.txt`). "
        "Alternative: `fdapi_test.py` sends the call for you. Steps: customer testing checklist, sheet Photos to base64.")


PHOTO_GUIDE = """## UTILITIES TO RUN FIRST (to put photos into a call)

| Utility | What it does | Run | Path to define |
|---|---|---|---|
| **`img2b64.py`** | Turns your photos into base64 text, or builds the whole JSON body of a call, for you to paste into Swagger or send with curl. Needs no key; sends nothing. | `python img2b64.py --body enroll --user E-001 --name "Person One" --group site-1 p1_a.jpg p1_b.jpg p1_c.jpg` | Photos IN: folder `photos` (change with `--photos <folder>` or `FDAPI_PHOTOS`). Files OUT: folder `base64` (change with `--out <folder>` or `FDAPI_BASE64`). |
| **`fdapi_test.py`** | Sends the call for you (it encodes the photos itself) and prints the answer. Needs your key. | `python fdapi_test.py enroll --user E-001 --name "Person One" --group site-1 photos/p1_a.jpg photos/p1_b.jpg photos/p1_c.jpg` | Key in `FDAPI_KEY`, address in `FDAPI_URL` (your own shell, never in a file). Photos are read from the paths you write. |

Both utilities are in the customer testing pack (one folder, for example `C:\\fdapi-pack`). The steps follow.

### How to put a photo into a call (img2b64.py), step by step

A photo goes into the body as **base64 text**, never as a file or an address. The helper `img2b64.py` (in the customer testing pack, next to `fdapi_test.py`) makes that text for you. It needs only Python 3.8 or newer, no key, and sends nothing.

**1. Put the photos in a folder.** The helper looks in `photos` (next to the helper) for JPG, JPEG or PNG files up to 12 MB. Change the place with `--photos <folder>` (or the setting `FDAPI_PHOTOS`).

**2. Make the text or the whole body.** Generated files go to `base64` (change with `--out <folder>` or the setting `FDAPI_BASE64`).

| What you want | Command | File written |
|---|---|---|
| One text file per photo | `python img2b64.py` (all photos) or `python img2b64.py p1_a.jpg` | `base64/p1_a.jpg.b64.txt` |
| The whole enrol body | `python img2b64.py --body enroll --user E-001 --name "Person One" --group site-1 p1_a.jpg p1_b.jpg p1_c.jpg` | `base64/enroll-body.json` |
| The whole verify body | `python img2b64.py --body verify --user E-001 --group site-1 b1.jpg b2.jpg b3.jpg` | `base64/verify-body.json` |
| The whole identify body | `python img2b64.py --body identify --group site-1 c1.jpg c2.jpg c3.jpg` | `base64/identify-body.json` |
| Live-person check | `python img2b64.py --body liveness d1.jpg d2.jpg d3.jpg` | `base64/liveness-body.json` |
| One frame to inspect | `python img2b64.py --body inspect --mode verify e1.jpg` | `base64/inspect-body.json` |
| Finish a head-turn challenge | `python img2b64.py --body complete --token <challenge_token> t1.jpg t2.jpg t3.jpg` | `base64/complete-body.json` |

**3. Use it.** In Swagger open the call, click **Try it out**, delete the text in **Edit Value**, paste the content of the `...-body.json` file and click **Execute** (authorize with your key first). With curl: `curl -X POST "$FDAPI_URL/v1/faces/enroll" -H "X-API-Key: $FDAPI_KEY" -H "Content-Type: application/json" --data @base64/enroll-body.json`.

**Example.** Photos `p1_a.jpg`, `p1_b.jpg`, `p1_c.jpg` are in `photos`:

```
> python img2b64.py --body enroll --user E-001 --name "Person One" --group site-1 p1_a.jpg p1_b.jpg p1_c.jpg
Body written: C:\\fdapi-pack\\base64\\enroll-body.json  (412874 bytes)
Send it to /v1/faces/enroll (Swagger: paste the file content into Edit Value; curl: --data @base64/enroll-body.json).
```

The file starts like this (the photo text is very long; shortened here):

```
{"external_user_id": "E-001", "full_name": "Person One", "group_id": "site-1", "frames": ["/9j/4AAQSkZJRgABAQAAAQABAAD...", "/9j/4AAQSkZJRgABAQAAAQABAAD...", "/9j/4AAQSkZJRgABAQAAAQABAAD..."]}
```

A file that is not really a JPEG or PNG, a picture above 12 MB, or a wrong number of photos (2 to 5 for a burst) is refused by the helper with a plain message before anything is sent.
"""


def apply(spec: dict[str, Any]) -> dict[str, Any]:
    """Puts the field texts, the example values and the example bodies on the document (in place) and returns it."""
    info = spec.setdefault("info", {})
    if PHOTO_GUIDE not in str(info.get("description", "")):
        info["description"] = PHOTO_GUIDE.strip() + "\n\n---\n\n" + str(info.get("description", ""))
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
        operation["description"] = NOTE.replace("{command}", COMMANDS[path]) + "\n\n" + str(operation.get("description", ""))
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
