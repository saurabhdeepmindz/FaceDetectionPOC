#!/usr/bin/env python3
"""
FaceDetectAPI test helper (standard library only; Python 3.8 or newer).

Sends photos to the device API for you, so you do not have to encode them by hand.

  Set the key once (do not paste it into chat or e-mail):
    Windows PowerShell :  $env:FDAPI_KEY = "fdk_..."
    Linux / Mac / Git Bash:  export FDAPI_KEY="fdk_..."
  Set the address once (or pass --url):
    FDAPI_URL = https://recognition-api-production-85723788.up.railway.app

  Enrol a person (2 or 3 photos of the same face from the same camera, same size):
    python fdapi_test.py enroll   --user E-001 --name "Asha Rao" --group site-1 a1.jpg a2.jpg a3.jpg
  Check that a photo set is that person:
    python fdapi_test.py verify   --user E-001 --group site-1 b1.jpg b2.jpg b3.jpg
  Find who a photo set is within a group:
    python fdapi_test.py identify --group site-1 c1.jpg c2.jpg c3.jpg
  Live-person check only (needs the "Standalone live-person check" capability switched on for your tenant by us):
    python fdapi_test.py liveness d1.jpg d2.jpg d3.jpg
  Is one picture good enough to send (face present, size, position, light)? One photo; --mode verify (default) or enroll:
    python fdapi_test.py inspect --mode verify e1.jpg
  Live-person session challenge (no photos; the answer holds a challenge_id you may pass to verify, identify or liveness with --challenge-id):
    python fdapi_test.py challenge            (add --flash for a flash sequence)
  Finish a check that was refused with HEAD_TURN_CHALLENGE_REQUIRED (token from that answer; 2 to 5 new photos taken while the head turns):
    python fdapi_test.py complete --token <challenge_token> t1.jpg t2.jpg t3.jpg
  No Swagger, no helper (Postman, curl): add --save-body body.json to any photo action. It writes the exact JSON that would be sent and sends nothing.
    curl -X POST "$FDAPI_URL/v1/faces/verify" -H "X-API-Key: $FDAPI_KEY" -H "Content-Type: application/json" --data @body.json
"""
import argparse
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request


def main() -> int:
    p = argparse.ArgumentParser(description="FaceDetectAPI test helper")
    p.add_argument("action", choices=["enroll", "verify", "identify", "liveness", "inspect", "challenge", "complete"])
    p.add_argument("photos", nargs="*", help="2 or more photos (JPEG or PNG) of the same face, same size (inspect: exactly one)")
    p.add_argument("--url", default=os.environ.get("FDAPI_URL", "https://recognition-api-production-85723788.up.railway.app"))
    p.add_argument("--key", default=os.environ.get("FDAPI_KEY"), help="API key (better: set FDAPI_KEY)")
    p.add_argument("--user", help="employee id (enroll, verify)")
    p.add_argument("--name", help="full name (enroll)")
    p.add_argument("--mode", default="verify", choices=["verify", "enroll"], help="inspect only")
    p.add_argument("--group", default="site-1", help="site or group id")
    p.add_argument("--token", help="complete only: the challenge_token from the HEAD_TURN_CHALLENGE_REQUIRED answer")
    p.add_argument("--challenge-id", help="verify, identify, liveness: a challenge_id from the challenge action")
    p.add_argument("--flash", action="store_true", help="challenge only: ask for a flash sequence")
    p.add_argument("--save-body", help="write the JSON request body to this file and send nothing (for Postman or curl)")
    p.add_argument("--idempotency-key", help="enrol only: repeat the same value to repeat a call safely; default is a new value each time")
    a = p.parse_args()
    if not a.key:
        sys.exit("No key: set FDAPI_KEY or pass --key.")
    if a.action not in ("challenge",) and not a.photos:
        sys.exit("Give at least one photo.")
    body: dict = {"group_id": a.group, "frames": []}
    for photo in a.photos:
        with open(photo, "rb") as f:
            body["frames"].append(base64.b64encode(f.read()).decode("ascii"))
    route = a.action
    if a.action == "liveness":
        body = {"frames": body["frames"]}
    elif a.action == "inspect":
        if len(body["frames"]) != 1:
            sys.exit("inspect takes exactly one photo.")
        route = "inspect-frame"
        body = {"image": body["frames"][0], "mode": a.mode}
    if a.action == "complete":
        if not a.token:
            sys.exit("--token is needed for complete.")
        route = "challenge-complete"
        body = {"challenge_token": a.token, "frames": body["frames"]}
    if a.challenge_id and a.action in ("verify", "identify", "liveness"):
        body["challenge_id"] = a.challenge_id
    if a.action in ("enroll", "verify"):
        if not a.user:
            sys.exit("--user is needed for " + a.action)
        body["external_user_id"] = a.user
    if a.action == "enroll":
        body["full_name"] = a.name or a.user
    headers = {"X-API-Key": a.key, "Content-Type": "application/json"}
    if a.action == "enroll":
        headers["Idempotency-Key"] = a.idempotency_key or f"test-{int(time.time() * 1000)}"
    path = "/v1/sessions/challenge" + ("?flash=true" if a.flash else "") if a.action == "challenge" else "/v1/faces/" + route
    if a.action == "challenge":
        body = {}
    if a.save_body:
        with open(a.save_body, "w", encoding="utf-8") as f:
            json.dump(body, f)
        print(f"Wrote {a.save_body}. POST it to {a.url.rstrip('/')}{path} with the header X-API-Key.")
        return 0
    request = urllib.request.Request(a.url.rstrip("/") + path, data=json.dumps(body).encode("utf-8"), headers=headers, method="POST")
    started = time.time()
    try:
        with urllib.request.urlopen(request, timeout=120) as reply:
            status, text = reply.status, reply.read().decode("utf-8")
    except urllib.error.HTTPError as error:
        status, text = error.code, error.read().decode("utf-8", "replace")
    except urllib.error.URLError as error:
        sys.exit(f"Could not reach {a.url}: {error.reason}")
    try:
        data = json.loads(text)
    except ValueError:
        print("HTTP", status, text[:500])
        return 1
    seconds = time.time() - started
    err = data.get("error") or {}
    inner = data.get("data") or {}
    print(f"HTTP {status}   outcome: {data.get('outcome')}   time: {seconds:.1f} s   request_id: {data.get('request_id')}")
    if err:
        print(f"error: {err.get('code')} - {err.get('message')} {('(' + err['hint'] + ')') if err.get('hint') else ''}")
    for k in ("matched", "similarity", "best_similarity", "threshold_used", "external_user_id", "enrolled", "is_live", "reason_code", "ready", "code", "hint", "challenge_id", "expires_at", "flash_sequence"):
        if k in inner:
            print(f"{k}: {inner[k]}")
    if isinstance(inner.get("best_match"), dict):
        print("best_match:", inner["best_match"])
    if isinstance(inner.get("liveness"), dict):
        print("liveness:", inner["liveness"])
    print("--- full answer ---")
    print(json.dumps(data, indent=2))
    return 0 if status < 400 else 1


if __name__ == "__main__":
    sys.exit(main())
