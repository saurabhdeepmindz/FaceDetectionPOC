"""R133 end-to-end run against a running recognition API (customer photos are read from a folder and never stored in the repo).
Usage: FDAPI_KEY=... python e2e_r133.py <url> <photos_dir> <phase: enrol|search> <out.json> [state.json]
Folder holds enrolled_<id>.jpg and probe_<id>.jpg (the customer's second dataset). The first half of the ids (sorted) is enrolled, the second half stays unknown (strangers)."""
import base64, json, os, sys, time, urllib.request, urllib.error, uuid
from pathlib import Path

url, photos, phase, out = sys.argv[1], Path(sys.argv[2]), sys.argv[3], sys.argv[4]
state_file = sys.argv[5] if len(sys.argv) > 5 else None
key = os.environ["FDAPI_KEY"]
ids = sorted(p.stem.split("_", 1)[1] for p in photos.glob("enrolled_*.jpg") if (photos / f"probe_{p.stem.split('_', 1)[1]}.jpg").exists())
known, strangers = ids[: len(ids) // 2], ids[len(ids) // 2 :]

def call(path, body, idem=False):
    time.sleep(1.1)  # the platform limit is 60 calls a minute for one key
    h = {"X-API-Key": key, "Content-Type": "application/json"}
    if idem:
        h["Idempotency-Key"] = uuid.uuid4().hex
    r = urllib.request.Request(url + path, data=json.dumps(body).encode(), headers=h, method="POST")
    try:
        with urllib.request.urlopen(r, timeout=120) as f:
            return f.status, json.loads(f.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")

b64 = lambda p: base64.b64encode(Path(p).read_bytes()).decode()
res = {"phase": phase, "known": len(known), "strangers": len(strangers), "rows": []}
if phase == "enrol":
    state = json.load(open(state_file)) if state_file and Path(state_file).exists() else {"enrolled": []}
    for i in known:
        if i in state["enrolled"]:
            continue
        s, d = call("/v1/faces/enroll", {"external_user_id": i, "full_name": f"P {i}", "group_id": "site-1", "image": b64(photos / f"enrolled_{i}.jpg")}, True)
        err = d.get("error") or {}
        outcome = d.get("outcome")
        res["rows"].append({"id": i, "http": s, "result": outcome if s == 200 else err.get("code"), "message": err.get("message")})
        if s == 200 and outcome == "enrolled":
            state["enrolled"].append(i)
    json.dump(state, open(state_file, "w"))
elif phase == "enrol1":
    # the customer's first dataset: new people, one photo each (the first 40 by id), each refused or accepted on its own
    ids1 = sorted(p.stem.split("_", 1)[1] for p in photos.glob("enrol_*.jpg"))[:40]
    state = json.load(open(state_file))
    for i in ids1:
        who = "D1-" + i
        if who in state["enrolled"]:
            continue
        s, d = call("/v1/faces/enroll", {"external_user_id": who, "full_name": f"P {i}", "group_id": "site-1", "image": b64(photos / f"enrol_{i}.jpg")}, True)
        err = d.get("error") or {}
        outcome = d.get("outcome")
        res["rows"].append({"id": who, "http": s, "result": outcome if s == 200 else err.get("code"), "message": err.get("message")})
        if s == 200 and outcome == "enrolled":
            state["enrolled"].append(who)
    json.dump(state, open(state_file, "w"))
else:
    state = json.load(open(state_file))
    for i in known + strangers:
        s, d = call("/v1/faces/identify", {"group_id": "site-1", "image": b64(photos / f"probe_{i}.jpg")})
        data = d.get("data") or {}
        err = d.get("error") or {}
        who = (data.get("best_match") or {}).get("external_user_id") if data.get("matched") else None
        res["rows"].append({"id": i, "enrolled": i in state["enrolled"], "stranger": i in strangers, "http": s, "result": d.get("outcome") if s == 200 else err.get("code"), "who": who, "similarity": data.get("best_similarity")})
json.dump(res, open(out, "w"), indent=1)
from collections import Counter
print(Counter((r["result"]) for r in res["rows"]))
