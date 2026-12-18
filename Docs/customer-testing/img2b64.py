#!/usr/bin/env python3
"""
img2b64: turns photos into base64 text, and builds the JSON body of a call, for Swagger, Postman or curl.
Standard library only (Python 3.8 or newer). It sends nothing and needs no key.

WHERE THINGS GO (you may change both places with the two location parameters)
    --photos FOLDER   where your photos (JPG, JPEG or PNG) are         default: ./photos     (or the setting FDAPI_PHOTOS)
    --out FOLDER      where the generated files are written            default: ./base64     (or the setting FDAPI_BASE64)
  Put the photos in the photos folder first. The folders are made for you if they are missing.

1) Convert every photo of the photos folder to a base64 text file (one file per photo, in the out folder):
       python img2b64.py
   p1_a.jpg  ->  base64/p1_a.jpg.b64.txt   (one line of text: paste it into a Swagger "frames" or "image" field)
   Convert only some photos:   python img2b64.py p1_a.jpg p1_b.jpg
   Another place:              python img2b64.py --photos D:\\my-photos --out D:\\my-base64

2) Build the whole JSON body of a call (the photos are put inside it), then paste the file into Swagger "Edit Value",
   or send it with curl / Postman:
       python img2b64.py --body enroll   --user E-001 --name "Person One" --group site-1 p1_a.jpg p1_b.jpg p1_c.jpg
       python img2b64.py --body verify   --user E-001 --group site-1 b1.jpg b2.jpg b3.jpg
       python img2b64.py --body identify --group site-1 c1.jpg c2.jpg c3.jpg
       python img2b64.py --body liveness d1.jpg d2.jpg d3.jpg
       python img2b64.py --body inspect  --mode verify e1.jpg
       python img2b64.py --body complete --token <challenge_token> t1.jpg t2.jpg t3.jpg
   It writes  base64/<call>-body.json  and prints the path. Photos named without a folder are looked for in the photos folder.
"""
import argparse
import base64
import json
import os
import sys

MAX_BYTES = 12 * 1024 * 1024  # the service refuses a picture above this size
KINDS = ("enroll", "verify", "identify", "liveness", "inspect", "complete")
URLS = {"enroll": "/v1/faces/enroll", "verify": "/v1/faces/verify", "identify": "/v1/faces/identify", "liveness": "/v1/faces/liveness",
        "inspect": "/v1/faces/inspect-frame", "complete": "/v1/faces/challenge-complete"}
EXT = (".jpg", ".jpeg", ".png")


def kind_of(data):
    """jpeg or png by the first bytes (the file name is not trusted), or None."""
    if data[:3] == b"\xff\xd8\xff":
        return "jpeg"
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return "png"
    return None


def find(name, photos):
    path = name if os.path.isabs(name) or os.path.exists(name) else os.path.join(photos, name)
    if not os.path.isfile(path):
        sys.exit(f"Photo not found: {name} (looked in {photos}). Put it in the photos folder or give the full path.")
    return path


def encode(path):
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        sys.exit(f"{os.path.basename(path)} is {len(data) // 1024 // 1024} MB; the service takes pictures up to 12 MB. Make it smaller first.")
    if kind_of(data) is None:
        sys.exit(f"{os.path.basename(path)} is not a JPEG or PNG picture (checked by its content).")
    return base64.b64encode(data).decode("ascii")  # one line, no line breaks, no data: prefix


def main():
    ap = argparse.ArgumentParser(description="Photos to base64 text, and the JSON body of a call.", formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    ap.add_argument("files", nargs="*", help="photo file names (default: every JPG, JPEG and PNG in the photos folder)")
    ap.add_argument("--photos", default=os.environ.get("FDAPI_PHOTOS", "photos"), help="folder with the photos (default ./photos or the setting FDAPI_PHOTOS)")
    ap.add_argument("--out", default=os.environ.get("FDAPI_BASE64", "base64"), help="folder for the generated files (default ./base64 or the setting FDAPI_BASE64)")
    ap.add_argument("--body", choices=KINDS, help="build the JSON body of this call instead of one text file per photo")
    ap.add_argument("--user", help="external_user_id (enroll, verify)")
    ap.add_argument("--name", help="full_name (enroll)")
    ap.add_argument("--group", help="group_id (enroll, verify, identify)")
    ap.add_argument("--mode", default="verify", choices=("verify", "enroll"), help="inspect: what the photo is for")
    ap.add_argument("--token", help="challenge_token (complete)")
    a = ap.parse_args()

    os.makedirs(a.photos, exist_ok=True)
    os.makedirs(a.out, exist_ok=True)
    names = a.files or sorted(n for n in os.listdir(a.photos) if n.lower().endswith(EXT))
    if not names:
        sys.exit(f"No photos found. Put JPG or PNG files in the folder: {os.path.abspath(a.photos)}")
    paths = [find(n, a.photos) for n in names]

    if not a.body:
        for path in paths:
            text = encode(path)
            target = os.path.join(a.out, os.path.basename(path) + ".b64.txt")
            with open(target, "w", encoding="ascii") as handle:
                handle.write(text)
            print(f"{os.path.basename(path)} -> {target}  ({len(text)} characters)")
        print(f"Done: {len(paths)} file(s) in {os.path.abspath(a.out)}. Paste one line into a Swagger frames or image field.")
        return

    need = {"enroll": ("user", "name", "group"), "verify": ("user", "group"), "identify": ("group",), "complete": ("token",)}.get(a.body, ())
    missing = [f"--{n}" for n in need if not getattr(a, n)]
    if missing:
        sys.exit(f"For --body {a.body} also give: {', '.join(missing)}")
    photos = [encode(p) for p in paths]
    if a.body == "inspect":
        if len(photos) != 1:
            sys.exit("inspect takes exactly one photo.")
        body = {"image": photos[0], "mode": a.mode}
    else:
        if not 2 <= len(photos) <= 5:
            sys.exit(f"{a.body} takes 2 to 5 photos; you gave {len(photos)}.")
        body = {}
        if a.body in ("enroll", "verify"):
            body["external_user_id"] = a.user
        if a.body == "enroll":
            body["full_name"] = a.name
        if a.body in ("enroll", "verify", "identify"):
            body["group_id"] = a.group
        if a.body == "complete":
            body["challenge_token"] = a.token
        body["frames"] = photos
    target = os.path.join(a.out, f"{a.body}-body.json")
    with open(target, "w", encoding="ascii") as handle:
        json.dump(body, handle)
    print(f"Body written: {os.path.abspath(target)}  ({os.path.getsize(target)} bytes)")
    print(f"Send it to {URLS[a.body]} (Swagger: paste the file content into Edit Value; curl: --data @{target}).")


if __name__ == "__main__":
    main()
