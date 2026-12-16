# Trying the device (recognition) API (R77 stand-ins, R78 real models; Railway on real models, checked 16 Dec 2026)

**What it is.** The device API (`/v1/faces/enroll`, `/verify`, `/identify`) runs on the real database, real API keys, real limits and real call logs. Two modes:

- **Your PC (since R78): REAL models.** Send real photos (JPEG or PNG, base64). YuNet finds the face, the presence gate judges size, position, angle, sharpness and light, AuraFace makes the template, MiniFASNet checks it is a live person. Download the model files once with `bash models/fetch-models.sh`. A burst needs **2 or more frames of the same size** from the same camera.
- **Railway: REAL models (checked 16 December 2026).** `PIPELINE_STAND_INS=false` is set on the Railway recognition API and a test with real photos showed real gate figures, a live-person verdict, the duplicate-face guard and similarities between different people below the threshold. Earlier notes (to 11 December) said Railway ran stand-ins; that is no longer true. Speed on Railway is that of a small server, not the production figures. Stand-ins (text as the picture) remain available by setting `PIPELINE_STAND_INS=true`.

Switch on your PC: `PIPELINE_STAND_INS=true` in `~/.fdapi/.env.deploy` gives stand-ins; empty or false gives the real models.

| Where | Address | Swagger |
|---|---|---|
| Railway | https://recognition-api-production-85723788.up.railway.app | `/docs` on that address |
| Your PC | http://127.0.0.1:8020 | http://127.0.0.1:8020/docs |

## 1. Get a key
Sign in to the console as the tenant Administrator, open **API Keys**, make a key. The key is shown once. The tenant needs the scopes `enroll` (to enrol) and `recognize` (to verify and identify).

## 2. Call it
With the real models send photos, for example `frames` = base64 of two JPEG frames of the same face taken a moment apart. With the stand-ins use text as below. Send the key in the header `X-API-Key`. Enrol also needs a new `Idempotency-Key` value each time.

```
P=$(printf 'face-asha' | base64); P2=$(printf 'face-asha-2' | base64)
curl -X POST $URL/v1/faces/enroll -H "X-API-Key: $KEY" -H "Idempotency-Key: t1" -H "Content-Type: application/json" \
  -d "{\"external_user_id\":\"E-1\",\"full_name\":\"Asha Rao\",\"group_id\":\"site-1\",\"frames\":[\"$P\",\"$P2\"]}"
curl -X POST $URL/v1/faces/verify -H "X-API-Key: $KEY" -H "Content-Type: application/json" \
  -d "{\"external_user_id\":\"E-1\",\"group_id\":\"site-1\",\"frames\":[\"$P\",\"$P2\"]}"      # matched, similarity 1.0
curl -X POST $URL/v1/faces/identify -H "X-API-Key: $KEY" -H "Content-Type: application/json" \
  -d "{\"group_id\":\"site-1\",\"frames\":[\"$P\",\"$P2\"]}"                                   # best match E-1
```
A different text (for example `face-bob`) is a different face: verify answers `not_matched`. The result appears in the console Dashboard and Usage pages.

## 3. What to expect with the real models
- A good photo: `enrolled` or `matched` with a similarity (about 0.9 or higher for the same person in one session on a public sample face).
- No face: `NO_FACE`; face too small or too far: `ROAMING_TOO_FAR`; other gate codes: off-centre, turned, tilted, blurry, too dark or too bright; frames of different sizes: `INVALID_IMAGE`.
- **Open:** the head-angle figures are estimated from the landmarks (calibrate on ABC photos); the saved tenant policy (strictness, face size, head angle, live-person pass mark) is read since R84 and R88; `/v1/faces/inspect-frame` and `/v1/faces/liveness` work since R83 with the real models (liveness needs the tenant capability *Standalone live-person check*; inspect-frame is not available in stand-in mode); accuracy and speed on ABC pictures are not measured.
- With the stand-ins, speed and accuracy figures mean nothing. A check with only one photo uses the field `image`; `frames` needs 2 to 5 photos (the helper `fdapi_test.py` always sends `frames`).

## 4. The two standalone calls (R83)
- `POST /v1/faces/inspect-frame` with `{"image": "<base64>", "mode": "verify"}` (or `enroll`): tells whether one picture is good enough (`ready`, `code`, `hint`, `figures`). No log row is written.
- `POST /v1/faces/liveness` with `{"frames": ["<base64>", "<base64>"]}`: the live-person check only. Needs the capability switched on for the tenant (Super Administrator, tenant page, Capabilities); otherwise 403 `FEATURE_NOT_ENABLED`.
- Both read the tenant's saved policy values (30 seconds at most to take effect).
- The helper `Docs/customer-testing/fdapi_test.py` has `inspect` and `liveness` actions.

Deployed 10 December 2026 (R103 to R107): the Railway recognition API runs the new code (stand-in models at that date; real models since a later change, see the first section): `/health/ready` is ready and `POST /v1/faces/challenge-complete` is in its OpenAPI and answers 401 without a key. The duplicate-face guard skips itself with stand-in models; the head-turn challenge and the 3D pose are proved by tests only, not on real faces.
