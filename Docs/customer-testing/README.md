# customer-testing

Everything a customer needs to test the FDAPI device API on the hosted service, and the record of the test runs. Written for the customer's tester and for the person at Deepmindz who supports them.

**Checklist version 2.0 (23 December 2026, release R133).** Both checklists carry a version number (title row, sheet **Version history** and **Summary**). Version 1.0 was the checklist of release R132. In version 2.0 the new steps (group **L. Photo limits (R133)**, rows R133-8.1 to R133-10.3, 17 rows) have a **yellow background**; test those first. The Summary sheet counts the yellow rows separately.

## Files

| File | What it is |
|---|---|
| `TESTING-STEPS.md` / `.html` | The steps in plain words (the addresses shown are the Railway demo ones; the Azure copy is `TESTING-STEPS-AZURE.md`): sign in, make a key, enrol, verify, identify, refusals, look-back, newer features. Section 8 (R133) tests the nine values on the page Match Strictness and Policy and the preset button; section 9 is the test for strangers and fake photos with its pass criteria. Section 7 tests the API without Swagger: the address, headers and body of every step (7.1), the enrol fields (7.1a), how a photo goes into a call (7.0, 7.0a) and how to test a live photo (7.2). |
| `TESTING-STEPS-AZURE.md` / `.html` | The Azure (production) copy of the steps: the same steps with the addresses of `https://fdapi.deepmindz.ai` (sign-in page `/login`, Swagger `/docs`, calls `/v1/...`) and the checklist `TESTING-CHECKLIST-AZURE.xlsx`. |
| `TESTING-CHECKLIST.xlsx` | The blank checklist for the **Railway (demo)** service, `https://recognition-api-production-85723788.up.railway.app` (console `https://console-production-57a0ab39.up.railway.app`). Sheet **Checklist**: one row per step with the Method, Full URL, Headers, Body, Values, plain words, **Utility to run**, **Steps to run the utility**, **Path to define**, then **Done** (dropdown) and **Notes**. One sheet per call with its fields, plain meaning and an example: **Enrol body fields**, **Verify fields**, **Identify fields**, **Inspect frame fields**, **Liveness fields**, **Challenge fields**, **Challenge-complete fields**, **Erase fields**. Also **How to send a photo**, **Photos to base64** and **Summary** (counts of Done, Failed, Not possible). |
| `TESTING-CHECKLIST-AZURE.xlsx` | The same checklist, step for step, for the **Azure (production)** server `https://fdapi.deepmindz.ai` (Swagger `https://fdapi.deepmindz.ai/docs`; the console and the device API share that one address). Every address is changed; the sheets, columns and steps are the same. It has one extra sheet, **Azure server check 2026-12-18**, with what Deepmindz checked on the server before handing it over (alive, ready, Swagger, console page, calls without a key refused, metrics closed, certificate). A key made on the Railway demo does not work on Azure: make a new one there. |
| `../releases/R133/CUSTOMER-RELEASE-NOTE-R133.md` / `.html` | The release note of R133 for your project and operations people: what was found in the photos of the 22 December 2026 test, the nine values prepared for your tenant, the measured result, and what we need from you (the stranger and fake-photo test of section 9 of the steps). |
| `TESTING-CHECKLIST-RESULTS-2026-12-16.xlsx` | The same workbook as filled in for the run of 16 December 2026 (a record; keep it as it is). |
| `TESTING-REPORT-2026-12-16.md` / `.html` | The report of that run: what passed, what was refused and why, and what we changed because of it. |
| `fdapi_test.py` | Helper that sends the calls for you (it encodes the photos itself): `enroll`, `verify`, `identify`, `liveness`, `inspect`, `challenge`, `complete`. Needs your key in `FDAPI_KEY` and the address in `FDAPI_URL`. `--save-body body.json` writes the body and sends nothing. |
| `img2b64.py` | Helper that turns photos into base64 text, or builds the whole JSON body of a call (`--body enroll`, `verify`, `identify`, `liveness`, `inspect`, `complete`). Needs no key and sends nothing. |
| `testing-keys/` | Never published or committed (excluded in the repository and on the review site). Keep any key file here and nowhere else. |

## Quick start

1. Make a folder (for example `C:\fdapi-pack`) and put `fdapi_test.py` and `img2b64.py` in it. Make a folder `photos` inside it and copy your JPG or PNG photos there.
2. Set the key and address in your own shell (never in a file, chat or e-mail): PowerShell `$env:FDAPI_KEY = "fdk_..."` and `$env:FDAPI_URL = "https://recognition-api-production-85723788.up.railway.app"` for the Railway demo, or `$env:FDAPI_URL = "https://fdapi.deepmindz.ai"` for Azure.
3. Follow the steps of your server and tick its checklist as you go: `TESTING-STEPS.html` with `TESTING-CHECKLIST.xlsx` (Railway demo), or `TESTING-STEPS-AZURE.html` with `TESTING-CHECKLIST-AZURE.xlsx` (Azure production) (Done and Notes are the last columns).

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

- Swagger of the device API: Railway demo `https://recognition-api-production-85723788.up.railway.app/docs`, Azure production `https://fdapi.deepmindz.ai/docs` (both start with the utilities to run first); static copy in `Docs/openapi/`.
- Release notes of the changes to this pack: R128 to R133 in `Docs/releases/`.
- Cloud set-up guides: `Docs/AWS-Cloud-Deployment/`.
