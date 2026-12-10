# FaceDetectAPI reason codes

Made from the code by `scripts/export_reason_codes.py`; do not edit by hand. Every failed call answers with this body (the same shape on every route):

```json
{"request_id": "…", "outcome": "error", "data": null, "error": {"code": "TOO_BLURRY", "message": "The photo is blurred.", "hint": "Retake the photo."}}
```

A photo that is refused by the quality gate or the live-person check is **HTTP 422** (the figure below is 400 for `INVALID_IMAGE`). A person who is not matched is **not** an error: it is HTTP 200 with `matched: false`.

## Photo refusals (the person can fix these)

| Code | HTTP | Message the person may see | Hint | What the program should do |
|---|---|---|---|---|
| `INVALID_IMAGE` | 400 | The image could not be read. | Retake the photo. | Send plain base64 of a JPEG or PNG; send frames of the same size; send again with a fresh capture. |
| `NO_FACE` | 422 | No face was found. | Stand in front of the camera. | Ask the person to stand in front of the camera, then capture again. |
| `MULTIPLE_FACES` | 422 | More than one face was found. | One person only. | Ask for one person only in the frame, then capture again. |
| `MULTIPLE_FOREGROUND_FACES` | 422 | Two people are equally close. | Approach one at a time. | Ask the people to approach one at a time. |
| `ROAMING_TOO_FAR` | 422 | The face is too small in the frame. | Step closer. | Ask the person to step closer, then capture again. |
| `FACE_OFF_CENTER` | 422 | The face is outside the centre zone. | Centre your face. | Ask the person to centre the face. |
| `HEAD_TURNED_AWAY` | 422 | The head is turned away. | Look at the camera. | Ask the person to look at the camera. |
| `HEAD_TILTED_AWAY` | 422 | The head is tilted up or down. | Look at the camera. | Ask the person to look straight at the camera (not up or down). |
| `HEAD_TILTED_ROLL` | 422 | The head is tilted sideways. | Look at the camera. | Ask the person to hold the head level. |
| `TOO_BLURRY` | 422 | The photo is blurred. | Retake the photo. | Capture again; check focus and movement. |
| `TOO_DARK` | 422 | The photo is too dark. | Retake the photo. | Capture again with more light on the face. |
| `TOO_BRIGHT` | 422 | The photo is too bright. | Retake the photo. | Capture again with less light or no light behind or on the face. |
| `INVALID_OR_REPLAYED_CHALLENGE` | 422 | The challenge is unknown, expired or already used. | Start again. | Ask for a new challenge (`POST /v1/sessions/challenge`) and send the capture again. |
| `STATIC_REPLAY_DETECTED` | 422 | The frames look frozen or repeated. | Please show a live face. | Capture again with a live person; do not retry in a loop. |
| `SPOOF_DETECTED_PASSIVE_PAD` | 422 | A live face could not be confirmed. | Please show a live face. | Capture again with a live person; do not retry in a loop. |
| `SPOOF_DETECTED_MULTI_FRAME_PAD` | 422 | A live face could not be confirmed. | Please show a live face. | Capture again with a live person; do not retry in a loop. |
| `PLANAR_MOTION_SPOOF_DETECTED` | 422 | A live face could not be confirmed. | Please show a live face. | Capture again with a live person; do not retry in a loop. |
| `BORDERLINE_LOW_MOTION_SPOOF` | 422 | A live face could not be confirmed. | Please try again. | Capture again; this may be a live person who did not move. |
| `SCREEN_GLARE_SPOOF_SUSPECTED` | 422 | A live face could not be confirmed. | Please try again. | Capture again away from screens and glare. |
| `IR_NO_LIVE_FACE` | 422 | A live face could not be confirmed. | Please show a live face. | Capture again with a live person (infrared option). |
| `IR_FLAT_SURFACE_SPOOF` | 422 | A live face could not be confirmed. | Please show a live face. | Capture again with a live person (infrared option). |
| `USER_NOT_ENROLLED` | 422 | This person is not enrolled. | Contact the administrator. | The person has no face on file in this group: enrol first, or send the person to the administrator. |
| `DUPLICATE_FACE_DETECTED` | 422 | This face is already enrolled under another ID. | Contact the administrator. | The face is already on file for another employee of this tenant: do not enrol it again; send the case to the administrator. |
| `HEAD_TURN_CHALLENGE_REQUIRED` | 422 | A short turn of the head is needed to confirm a live face. | Turn your head slightly as asked and send a new capture. | Not a spoof refusal: show the person the instruction in `error.details`, capture 2 to 5 photos while the head turns, and send them with the token to `POST /v1/faces/challenge-complete` within the time given. Do not send the same token twice. |
| `HEAD_TURN_CHALLENGE_FAILED` | 422 | A live face could not be confirmed. | Please show a live face. | Capture again with a live person; do not retry in a loop. |

The messages of the spoof codes are deliberately alike, so a reply does not teach which rule fired.

## Platform codes

| Code | HTTP | Meaning | What the program should do |
|---|---|---|---|
| `INVALID_REQUEST` | 400 | The body, a header or a field is not valid. The reply names each field. | Fix the request; do not retry unchanged. |
| `UNAUTHORIZED` | 401 | No key, or an unknown, revoked or malformed key. The same reply for every case. | Check the key; ask the tenant Administrator for a new one. |
| `FORBIDDEN` | 403 | The key has no right for this call (the scope is missing). | Use a key with the scope the call needs (`enroll` or `recognize`). |
| `TENANT_SUSPENDED` | 403 | The tenant is suspended or offboarded. The same reply for both. | Contact the platform owner. |
| `FEATURE_NOT_ENABLED` | 403 | A capability of the tenant is off (for example the standalone live-person check). | Ask the platform owner to switch the capability on. |
| `PAYLOAD_TOO_LARGE` | 413 | The body or a picture is too large (a picture is at most 12 MB). | Send a smaller picture (the longest side is reduced to 1280 pixels anyway). |
| `RATE_LIMITED` | 429 | Too many calls for this key. The reply carries `Retry-After`. | Wait for `Retry-After` seconds; use back-off, do not retry at once. |
| `ALLOWANCE_EXCEEDED` | 429 | The tenant's monthly allowance is used up. | Contact the tenant Administrator or the platform owner. |
| `SERVICE_UNAVAILABLE` | 503 | A service the call needs is not available (for example a model file). | Retry after a short wait; the check was not done. |
| `USER_NOT_ENROLLED` | 422 | Verify was asked for a person with no face on file. | Enrol the person first. |

Calls that return a list or counters also send `X-RateLimit-Limit` and `X-RateLimit-Remaining` on every answer.
