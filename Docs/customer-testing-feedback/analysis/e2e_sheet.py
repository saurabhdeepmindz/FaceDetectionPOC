"""R133 retest of every row of the customer's sheet on a deployed service (customer photos are read from a folder, never stored in the repo).
Usage: FDAPI_KEY=... python e2e_sheet.py <url> <photos_dir> <cells.json> <phase: enrol|seed|search> <out.json>
 enrol : sends enrol_<Person>.jpg of every row of 'Enrollment - Errors' as a new person
 seed  : enrols enrolled_<Person>.jpg of every row of 'Search - Errors' (the gallery the customer had), id S-<Person>
 search: identifies probe_<Person>.jpg of every row of 'Search - Errors' (expected: S-<Person>)"""
import base64, json, os, sys, time, urllib.request, urllib.error, uuid
from pathlib import Path
url, photos, cells, phase, out = sys.argv[1], Path(sys.argv[2]), json.load(open(sys.argv[3])), sys.argv[4], sys.argv[5]
key = os.environ["FDAPI_KEY"]
E, S = cells["Enrollment - Errors"][1:], cells["Search - Errors"][1:]
def call(path, body, idem=False):
    time.sleep(1.1)  # the platform limit is 60 calls a minute for one key
    h = {"X-API-Key": key, "Content-Type": "application/json"}
    if idem: h["Idempotency-Key"] = uuid.uuid4().hex
    r = urllib.request.Request(url + path, data=json.dumps(body).encode(), headers=h, method="POST")
    for attempt in range(4):
        try:
            with urllib.request.urlopen(r, timeout=120) as f: return f.status, json.loads(f.read())
        except urllib.error.HTTPError as e:
            d = json.loads(e.read() or b"{}")
            if e.code == 429: time.sleep(20); continue
            return e.code, d
    return 429, {}
b64 = lambda p: base64.b64encode(Path(p).read_bytes()).decode()
res = {}
for r in (E if phase == "enrol" else S):
    p = r[2]
    if phase == "enrol":
        s, d = call("/v1/faces/enroll", {"external_user_id": p, "full_name": f"R133 test {p}", "group_id": "site-1", "image": b64(photos / f"enrol_{p}.jpg")}, True)
    elif phase == "seed":
        s, d = call("/v1/faces/enroll", {"external_user_id": "S-" + p, "full_name": f"R133 gallery {p}", "group_id": "site-1", "image": b64(photos / f"enrolled_{p}.jpg")}, True)
    else:
        s, d = call("/v1/faces/identify", {"group_id": "site-1", "image": b64(photos / f"probe_{p}.jpg")})
    data, err = d.get("data") or {}, d.get("error") or {}
    row = {"http": s, "outcome": d.get("outcome"), "code": err.get("code"), "request_id": d.get("request_id")}
    if phase == "search":
        row.update(similarity=data.get("best_similarity"), found=(data.get("best_match") or {}).get("external_user_id") if data.get("matched") else None)
    else:
        row["live"] = (data.get("liveness") or {}).get("score")
    res[p] = row
json.dump(res, open(out, "w"), indent=1)
from collections import Counter
print(Counter(v["outcome"] if v["http"] == 200 else v["code"] for v in res.values()))
