# Release R131 - Photo to base64 helper (img2b64.py), with steps in the checklist, the testing steps and Swagger

Version 0.1 - cut 18 December 2026. Customer: ABC (placeholder). Status: **Built and tested; the Swagger text on Railway changes only when the recognition API is deployed** (deployment not yet done). Asked by the owner: testers could not tell how to turn a photo into base64 or where to keep the photos and the generated files.

## Scope
| Story | Title | Epic | Sprint |
|---|---|---|---|
| US-SEC01-026 | Swagger and the customer testing pack explain how to put a photo into a call | EPIC-SEC-01 | S256 |

## What changed
- **New helper** `Docs/customer-testing/img2b64.py` (Python 3.8+, standard library only, no key, sends nothing): turns JPG, JPEG and PNG photos into base64 text files, or builds the whole JSON body of a call (`--body enroll | verify | identify | liveness | inspect | complete`).
- **Where the files go:** photos in a folder `photos`, generated files in `base64`, both next to the helper; both places can be changed with `--photos <folder>` and `--out <folder>` (or the settings `FDAPI_PHOTOS` and `FDAPI_BASE64`); a photo can also be given by full path.
- **Safety checks before anything is sent:** the type is read from the content (JPEG or PNG), a picture above 12 MB is refused, a burst must have 2 to 5 photos (inspect exactly 1), and the options a call needs must be given.
- **Checklist** (`TESTING-CHECKLIST.xlsx`): new sheet "Photos to base64" (folder layout, every command, how to use the file in Swagger or curl, the two location parameters, what each message means); the steps that carry photos point to it; the sheet "How to send a photo" mentions the helper.
- **TESTING-STEPS** (md and html): new 7.0a with the same steps and an example run; step 7 now names the helper.
- **Swagger:** the page now opens with the section "How to put a photo into a call (img2b64.py)" (steps, command table, example run and the start of the file written), and each call's text carries its own exact command. `Docs/openapi/recognition-api.json` and `index.html` exported again.

Files: Docs/customer-testing/img2b64.py (new); backend apps/recognition_api/documentation/openapi_field_docs.py.

Tests: helper tried by hand on sample files (all photos, some photos, each body kind, a text file renamed .jpg refused, empty folder, missing options, folders from settings); documentation and security backend tests pass (571 passed, 3 xfailed); lint and structure checks clean.

## Not in this release
- A graphical tool; the helper is a command line program.
- Resizing large pictures for the user (the helper only refuses above 12 MB).

## Open points
- **Deploy:** the Railway recognition API shows the new Swagger text after its next deployment.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (documentation and security backend tests 571 passed, 3 xfailed; ruff and structure checks clean) |
| Regression of this release | Pass |
| Security (S) cases | Pass (documentation and a local helper only; nothing is sent, no key is read) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (18 December 2026) |
