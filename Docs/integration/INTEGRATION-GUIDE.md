# FaceDetectAPI: integration guide for the developers of ABC

Version 0.1 · 10 December 2026 · for the developers who connect a terminal, a gate PC or a back-end system to the FaceDetectAPI device API. The exact fields of every call are in the OpenAPI file (`recognition-api.json`, with the Swagger page `index.html`); the failure codes are in `REASON-CODES.md`. This guide says how the pieces fit and what a program must do.

> **Status of the test service.** The address below is a **test and demonstration** service (hosted outside India). It is not the India production environment. Do not send real personal data you are not allowed to send abroad; use test people and test photos.

## 1. What you get

| Call | Use it for |
|---|---|
| `POST /v1/faces/enroll` | Put a person's face on file (2 to 5 photos of the same face). A second enrolment of the same person replaces the first (version +1). |
| `POST /v1/faces/verify` | One to one: "is this the person with this ID?" Answer: `matched` true or false and a similarity. |
| `POST /v1/faces/identify` | One to many: "who in this group is this?" Answer: the best match and up to `top_k` candidates. |
| `POST /v1/faces/inspect-frame` | Is one camera frame good enough to send? Use it while the person stands in front of the terminal. No call-log row, not counted in usage. |
| `POST /v1/faces/liveness` | The live-person check on its own. Needs a capability switched on for your tenant. |
| `POST /v1/faces/identify-multi` | One photo of several people: each face (at most 8, biggest first) is checked for a live person and looked up in the group on its own; the answer has one entry per face. A refused face is an entry with its reason code, not an error. **Off unless the platform owner has switched it on** (403 `FEATURE_NOT_ENABLED`). Send `image` and `group_id` (and optionally `threshold`); not `frames`, `ir_image` or `challenge_id`. Each checked face counts as one check. Faces must be large enough to read: a small or blurred face is refused (`TOO_BLURRY`, `ROAMING_TOO_FAR`). |
| `POST /v1/faces/challenge-complete` | Finish a verify or identify that was answered with `HEAD_TURN_CHALLENGE_REQUIRED` (section 5): the token and 2 to 5 new photos taken while the head turns. The answer is the answer of the call that was refused. |
| `POST /v1/sessions/challenge` | A one-time challenge id to send with the next check (replay protection). |
| `GET /metrics` | Not for your program. The counters and timings of the service in the Prometheus text format, for the monitoring system. Answers only to the monitoring network or with the monitoring token; no person, key or tenant appears in it. |
| `GET /v1/telemetry/summary` and `GET /v1/telemetry/series` | The figures of the console Dashboard for your tenant, read with a key (read only): checks, outcomes, refusals by reason, allowance, graph points. Query: `from`, `to` (dates), `gate` (a group id), `step` (`day` or `hour`, series only). Needs the `recognize` scope. |
| `GET /v1/telemetry/parameters`, `GET /v1/telemetry/evaluations`, `GET /v1/telemetry/steps` and `GET /v1/telemetry/export` | The figures of the console's Accuracy and Speed page for your tenant, read with a key (read only): the eight parameters with target and status, the stored evaluation runs with the false-accept / false-reject and spoof curves, the time of each step of a check. `/export?panel=` (`parameters`, `threshold`, `spoof` or `steps`) downloads one panel as CSV; each download is recorded in the audit log and at most 20 are served a minute. Query: `run` (a run number; default the latest). A run of another tenant is 404. |
| `DELETE /v1/faces/{external_user_id}` | Erase a person for good (for example when they leave): the person and every face version of your tenant are removed together. Query: `group_id` (optional; the group the person is in). The answer holds only a `deletion_record_id`. A second call, or an unknown person, gives 404 `EMPLOYEE_NOT_FOUND`. Needs a key with the `erase` scope (tick *Erase people's data* when you make the key; keep such a key apart from the daily terminal keys). |
| `GET /health/live` | Is the process up? Reads nothing. |
| `GET /health/ready` | Is the service ready for calls (database, cache and model files there)? 200 `ready`, otherwise 503 `not_ready` with `ok` or `failed` per need. No key needed. Use it before you route traffic; keep your own calls on a time-out. |

The tenant (your organisation) is read from the API key. You never send a tenant id.

## 2. Before you start

1. **A key.** The tenant Administrator signs in to the console, opens **API Keys** and makes a key. It is shown **once**. Scopes: `enroll` (enrol) and `recognize` (verify, identify, inspect-frame, liveness, challenge). Keep it in a secret store; never in source, a mobile app or a log.
2. **An address.** Test service: `https://recognition-api-production-85723788.up.railway.app` (Swagger page at `/docs`, test service only).
3. **Cameras.** A frame is a JPEG or PNG. Face height at least about one fifth of the frame height and at least 80 pixels, face roughly centred, facing the camera, sharp, neither dark nor bright. Frames of one call must be the **same size** from the **same camera**.

## 3. The shape of every call

Request: JSON, header `X-API-Key: <key>`, `Content-Type: application/json`. Pictures are **plain base64** of the file bytes (no `data:` prefix, no web address). One picture is at most 12 MB; the service reduces the longest side to 1280 pixels, so there is no gain in sending more.

| Field | Where | Meaning |
|---|---|---|
| `frames` | enrol, verify, identify, liveness | 2 to 5 pictures of one face, a moment apart. Best accuracy and the strongest live-person check. |
| `image` | the same | One picture. Used only when `frames` is not sent; a weaker live-person check. |
| `ir_image` | the same | Optional infrared picture (infrared option). |
| `challenge_id` | the same | Optional challenge from `/v1/sessions/challenge`; works once. |
| `external_user_id` | enrol, verify | Your ID of the person, 1 to 64 characters, starting with a letter or digit. |
| `group_id` | enrol, verify, identify | A site or group, 1 to 64 plain characters. |
| `threshold` | verify, identify | Optional stricter value for this call. It can only make the check stricter than the tenant's value, never looser. |

An unknown field is refused (HTTP 400). Send the exact names above.

Reply, always the same envelope:

```json
{
  "request_id": "84e1dc7ab4994900a09507d1d60c2227",
  "outcome": "matched",
  "data": { "...": "the result of the call" },
  "error": null
}
```

On failure `outcome` is `"error"`, `data` is `null` and `error` is `{ "code", "message", "hint" }` (for a field problem it also lists the fields). **Log `request_id`** with every call; the tenant Administrator finds the call by it on the console Audit Log page.

Headers on every answer: `X-RateLimit-Limit`, `X-RateLimit-Remaining`; on 429 also `Retry-After` (seconds).

### A real answer (verify, a matching person, test service with the real models)

```json
{
  "outcome": "matched",
  "data": {
    "matched": true, "external_user_id": "P-3", "group_id": "photo",
    "similarity": 0.9687, "threshold_used": 0.42,
    "liveness": { "is_live": true, "tier": "burst", "score": 0.99, "reason": null },
    "gate": { "face_height_pct": 61.78, "face_center_offset_pct": 3.62, "yaw": 2.5, "pitch": 0.3, "roll": -1.9, "faces_found": 1, "background_faces_ignored": 0 },
    "timings_ms": { "capture": 477.8, "total": 1125.7 },
    "checks_not_run": [],
    "result": { "decision": "matched", "reason": null, "message": "Recognised.", "hint": null }
  },
  "error": null
}
```

- `matched` is true when `similarity` is at or above `threshold_used`. A person who does **not** match is still **HTTP 200** with `matched: false`; it is not an error.
- `result` is the block for the terminal screen (verify and identify). `decision` is `matched` or `not_matched`; for a completed non-match `reason` is `BELOW_THRESHOLD` (verify) or `NO_MATCH_IN_GROUP` (identify) and `message` and `hint` are plain text a terminal may show as they are. It holds nothing about attendance, shifts or late marks: your system decides what a match means. A non-match is HTTP 200, so no second call is needed.
- `checks_not_run` lists a check the tenant switched off (`presence`, `liveness`). Show it in your log; do not treat the person as live-checked when it says `liveness`.
- `liveness.tier` says how strong the check was (`burst` for 2 or more frames, `single`, `infrared`).

### A real refusal (a blurred photo)

```json
{
  "outcome": "error", "data": null,
  "error": { "code": "TOO_BLURRY", "message": "The photo is blurred.", "hint": "Retake the photo." }
}
```
HTTP 422. `message` and `hint` are written to be shown to the person at the terminal as they are.

## 4. Enrol a person

```
POST /v1/faces/enroll
X-API-Key: <key>            Idempotency-Key: <a new unique value for each enrolment>
{ "external_user_id": "E-001", "full_name": "Asha Rao", "group_id": "site-1", "frames": ["<base64>", "<base64>", "<base64>"] }
```

- **`Idempotency-Key` is required** for enrolment. Repeat the **same key with the same body** to repeat a call safely after a time-out: the second answer is the first answer and the person is not enrolled twice. Use a new key for each new enrolment.
- Reply `data`: `enrolled`, `template_version` (1, then 2 on re-enrolment), `quality` figures and `liveness`.
- The service keeps the face template (numbers), not the photo. No picture is stored or logged.
- Enrol in good conditions: the enrolment limits are stricter than a daily check (the face must be at least 20 percent of the frame height).

## 5. The daily check at a terminal (recommended flow)

```
loop while a person is in front of the camera:
    frame = camera.capture()
    r = POST /v1/faces/inspect-frame  {"image": b64(frame), "mode": "verify"}
    if r.data.ready is false:  show r.data.hint ("Step closer.", "Centre your face."...); continue
    frames = capture 3 frames about 100-300 ms apart (same size)
    r = POST /v1/faces/verify   (or /identify) {"frames": [...], ...}
    if HTTP 200:  show matched / not matched
    if HTTP 422:  show error.hint; the person tries again (see section 7)
    if HTTP 429 or 503:  wait and retry (section 7)
```

- `inspect-frame` is cheap; call it a few times a second. It writes no call-log row and is not counted in the usage figures; it does count towards the rate limit, so keep within your limit. `ready` is true when the frame would pass the gate. `mode` is `verify` (daily) or `enroll` (stricter).
- Verify and identify count towards the tenant's allowance and rate limit; every call is written to the call log (without pictures).
- **Identify** returns `matched`, `best_match` and `best_similarity`; the ranked `candidates` are sent to a device key only when the tenant has switched that on (by default they are not). Ask for at most `top_k` candidates. Group size matters for speed.
- **Head turn (R106):** when a burst is borderline (a dim face, glare, little movement) and not a clear spoof, verify and identify answer **422 `HEAD_TURN_CHALLENGE_REQUIRED`** instead of a spoof refusal. This is not a failure of the person. `error.details` holds `challenge_token`, `direction` (`turn_left` or `turn_right`, the person's own left or right on a camera picture that is not mirrored), `required_yaw_change_deg`, `expires_in_seconds` (about 35), `instruction` (a fixed sentence to show) and `complete_route`. Show the instruction, capture 2 to 5 photos while the head turns, and send `{"challenge_token": "...", "frames": [...]}` to `POST /v1/faces/challenge-complete` before the time ends. The token works **once**, for your tenant; a wrong, used or ended token gives `INVALID_OR_REPLAYED_CHALLENGE`. The whole check runs again on the new photos, so the answer is the answer of the first call (`matched` or not). A failed turn gives `HEAD_TURN_CHALLENGE_FAILED` (a spoof-type refusal: do not loop). A second challenge is never issued for the same attempt. Enrolment and the stand-alone live-person route do not use the challenge.
- **Ambiguous match (R108):** identify sets `ambiguous_match: true` when the best match has a runner-up within a small margin (default 0.04 similarity). The person is still matched; the flag asks the terminal to take a second look (for example a second check). It never names the other person; only an administrator-scope key sees the ranked candidates.
- **Challenge (optional hardening):** `POST /v1/sessions/challenge` returns `challenge_id`, `expires_at` and sometimes a `flash_sequence`; send the id in the next check. A challenge works **once**, for your tenant; reuse or expiry gives `INVALID_OR_REPLAYED_CHALLENGE` (422): ask for a new one.

## 6. What the tenant controls (so you do not hard-code it)

The tenant Administrator sets **match strictness** (the threshold; default 0.42, range 0.30 to 0.60), **minimum face size**, **largest head angle** and the **live-person pass mark** (default 0.58, range 0.58 to 0.95) on the console page *Match Strictness and Policy*. The checks use a saved value within 30 seconds. The reply shows the value used (`threshold_used`). The platform owner sets the allowance, the request limit and capabilities (for example the standalone live-person check) per tenant. Never copy a threshold into your program; read `threshold_used` from the answer.

## 7. Errors and retries

| HTTP | Meaning | What to do |
|---|---|---|
| 200 | The call worked (also for "not matched") | Read `outcome` and `data`. |
| 400 | The request is not valid, or a picture cannot be read (`INVALID_REQUEST`, `INVALID_IMAGE`) | A bug in the caller: fix it; do not retry unchanged. |
| 401 | No key or a wrong key (`UNAUTHORIZED`) | Check the key. Repeated wrong keys are limited. |
| 403 | No right for this call, suspended tenant, capability off | Do not retry; see `REASON-CODES.md`. |
| 413 | Too large | Send a smaller picture. |
| 422 | The photo was refused (quality gate or live-person check), or the person is not enrolled | Show `hint` to the person, let them try again. After **3 refusals in a row** for a person, stop and send them to an attendant. Do not loop automatically on the spoof codes. |
| 429 | Rate limit or allowance | Wait `Retry-After` seconds, then retry with back-off (1 s, 2 s, 4 s, at most 3 tries). |
| 503 | A service is not available (the check was not done) | Retry after a short wait; for a gate, decide the **fallback** (see section 9). |

Network time-out: for verify, identify and inspect-frame it is safe to send again. For enrol, send again with the **same** `Idempotency-Key`.

The full list of codes, with the status, the message and the action for each, is `REASON-CODES.md`.

## 8. Example code (Python, standard library only)

```python
import base64, json, os, urllib.request, urllib.error

URL = os.environ["FDAPI_URL"]          # e.g. the test service address
KEY = os.environ["FDAPI_KEY"]          # never in the source

def call(route, body, idempotency_key=None):
    headers = {"X-API-Key": KEY, "Content-Type": "application/json"}
    if idempotency_key:
        headers["Idempotency-Key"] = idempotency_key
    req = urllib.request.Request(URL + route, json.dumps(body).encode(), headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, json.load(e)

def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode("ascii")

status, reply = call("/v1/faces/verify", {"external_user_id": "E-001", "group_id": "site-1",
                                          "frames": [b64("a1.jpg"), b64("a2.jpg"), b64("a3.jpg")]})
if status == 200:
    print("matched" if reply["data"]["matched"] else "not matched", reply["data"]["similarity"])
else:
    print(reply["error"]["code"], reply["error"]["hint"], "request", reply["request_id"])
```

A ready helper with the same calls is `fdapi_test.py` in the customer testing pack (`enroll`, `verify`, `identify`, `liveness`, `inspect`). A curl example is in `DEVICE-API-TEST.md`.

## 9. Decisions ABC takes (they change the integration)

| Point | Why it matters |
|---|---|
| **Gate fallback** (Q-017): what the gate does when the service answers 503 or does not answer | Open the gate, keep it closed, or use a card: a business decision; the API cannot decide it. |
| **Photos per check** (Q-002, Q-008) | 3 frames give the best result; a terminal that can send only one picture gets a weaker live-person check. |
| **Result webhook** (Q-009) | A signed callback to ABC's system is optional and not built; today ABC reads the answer of the call. |
| **Terminal make and model** (OI-002) | Decides how the picture is taken and sent. |
| **Hosting** | Production will be hosted in India (AWS Mumbai is the plan). The address will change; keep it in a setting. |

## 10. Go-live checklist

- [ ] Keys are in a secret store; one key per terminal group; revoke a key from the console when a device is lost.
- [ ] The program logs `request_id`, the HTTP status and the `error.code` of every failed call (never the picture or the key).
- [ ] 422, 429 and 503 are handled as in section 7; no endless loops.
- [ ] Enrol uses a new `Idempotency-Key` each time and the same one on a repeat.
- [ ] Frames of one call have the same size; pictures are plain base64.
- [ ] The people have been told what is kept (a face template, not the photo) and the keep period; this is ABC's privacy notice.
- [ ] The accuracy for ABC's people and cameras has been **measured** in a pilot (the platform ships an evaluation command; the figures for ABC are not measured yet).

Version history: 0.1 (10 December 2026), first issue; 0.2 (R106): head-turn challenge and `challenge-complete`; the duplicate-face refusal `DUPLICATE_FACE_DETECTED` on enrolment (R105); 0.3 (R108 to R112): the `ambiguous_match` flag on identify and the group-photo call `identify-multi` (off by default).
