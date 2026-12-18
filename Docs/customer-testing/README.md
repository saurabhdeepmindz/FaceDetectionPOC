# customer-testing

Everything a customer needs to test the FDAPI device API on the hosted service, and the record of the test runs. Written for the customer's tester and for the person at Deepmindz who supports them.

## Files

| File | What it is |
|---|---|
| `TESTING-STEPS.md` / `.html` | The steps in plain words: sign in, make a key, enrol, verify, identify, refusals, look-back, newer features. Section 7 tests the API without Swagger: the address, headers and body of every step (7.1), the enrol fields (7.1a), how a photo goes into a call (7.0, 7.0a) and how to test a live photo (7.2). |
| `TESTING-CHECKLIST.xlsx` | The blank checklist to fill in. Sheet **Checklist**: one row per step with the Method, Full URL, Headers, Body, Values, plain words, **Utility to run**, **Steps to run the utility**, **Path to define**, then **Done** (dropdown) and **Notes**. One sheet per call with its fields, plain meaning and an example: **Enrol body fields**, **Verify fields**, **Identify fields**, **Inspect frame fields**, **Liveness fields**, **Challenge fields**, **Challenge-complete fields**, **Erase fields**. Also **How to send a photo**, **Photos to base64** and **Summary** (counts of Done, Failed, Not possible). |
| `TESTING-CHECKLIST-RESULTS-2026-12-16.xlsx` | The same workbook as filled in for the run of 16 December 2026 (a record; keep it as it is). |
| `TESTING-REPORT-2026-12-16.md` / `.html` | The report of that run: what passed, what was refused and why, and what we changed because of it. |
| `fdapi_test.py` | Helper that sends the calls for you (it encodes the photos itself): `enroll`, `verify`, `identify`, `liveness`, `inspect`, `challenge`, `complete`. Needs your key in `FDAPI_KEY` and the address in `FDAPI_URL`. `--save-body body.json` writes the body and sends nothing. |
| `img2b64.py` | Helper that turns photos into base64 text, or builds the whole JSON body of a call (`--body enroll`, `verify`, `identify`, `liveness`, `inspect`, `complete`). Needs no key and sends nothing. |
| `testing-keys/` | Never published or committed (excluded in the repository and on the review site). Keep any key file here and nowhere else. |

## Quick start

1. Make a folder (for example `C:\fdapi-pack`) and put `fdapi_test.py` and `img2b64.py` in it. Make a folder `photos` inside it and copy your JPG or PNG photos there.
2. Set the key and address in your own shell (never in a file, chat or e-mail): PowerShell `$env:FDAPI_KEY = "fdk_..."` and `$env:FDAPI_URL = "https://recognition-api-production-85723788.up.railway.app"`.
3. Follow `TESTING-STEPS.html` and tick `TESTING-CHECKLIST.xlsx` as you go (Done and Notes are the last columns).

## Where the photos and the generated files go

| Place | Default | Change it with |
|---|---|---|
| Your photos (input) | `photos` next to the helper | `--photos <folder>` or the setting `FDAPI_PHOTOS` |
| Generated base64 and body files (output) | `base64` next to the helper | `--out <folder>` or the setting `FDAPI_BASE64` |

Example: `python img2b64.py --body enroll --user E-001 --name "Person One" --group site-1 p1_a.jpg p1_b.jpg p1_c.jpg` writes `base64/enroll-body.json`; paste its content into Swagger **Edit Value** or send it with curl `--data @base64/enroll-body.json`.

## Rules for this folder

- No key, password or token is ever written in these files. The checklist and the steps say where to put a key (your own shell); a key that was shown by mistake is revoked.
- Edit the workbook with Excel closed on the other side: a file open in Excel cannot be saved by a script, and its lock file `~$...xlsx` must never be committed.
- After a change here, copy the folder to the review site with `python SOW-HTML/publish_sections.py` and deploy (`Docs/publish-site/README.md`).

## Related

- Swagger of the device API: `https://recognition-api-production-85723788.up.railway.app/docs` (it starts with the utilities to run first); static copy in `Docs/openapi/`.
- Release notes of the changes to this pack: R128 to R132 in `Docs/releases/`.
- Cloud set-up guides: `Docs/AWS-Cloud-Deployment/`.
