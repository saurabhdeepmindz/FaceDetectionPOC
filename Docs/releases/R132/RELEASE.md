# Release R132 - The photo utilities made visible: three new checklist columns and a "utilities to run first" block in Swagger

Version 0.1 - cut 18 December 2026. Customer: ABC (placeholder). Status: **Built and tested; the Swagger on Railway and the review site change only when deployed** (not yet done). Asked by the owner: the utilities (R131) were "hidden somewhere in the text, not very clearly visible".

## Scope
| Story | Title | Epic | Sprint |
|---|---|---|---|
| US-SEC01-026 | The testing checklist and Swagger name the utility, its steps and its paths on every step that needs one | EPIC-SEC-01 | S257 |

## What changed
- **Checklist** (`TESTING-CHECKLIST.xlsx`, sheet Checklist): three new columns before Done and Notes: **Utility to run**, **Steps to run the utility** (numbered, with the exact command of that step) and **Path to define (photos in, files out)**. Done moved to column N and Notes to O; the Done dropdown and the Summary formulas follow. Steps with photos (enrol, verify, identify, refusals, frame guidance, live-person, duplicate guard, head-turn) name `img2b64.py` (and `fdapi_test.py` as the alternative that sends the call); the Python, photos and pack steps say what to do; steps that need no utility say "Not needed".
- **Swagger:** the page now opens with a block **UTILITIES TO RUN FIRST** (a table of `img2b64.py` and `fdapi_test.py`: what each does, the command, the path to define) before the older text; the step-by-step guide follows it. Every call's text now begins with **UTILITY TO RUN FIRST** and its own command, the paths (photos IN `photos`, files OUT `base64`, changeable with `--photos` and `--out`) and how to use the file.
- `Docs/openapi/recognition-api.json` and `index.html` exported again.

Files: backend apps/recognition_api/documentation/openapi_field_docs.py; Docs/customer-testing/TESTING-CHECKLIST.xlsx.

Tests: documentation and security backend tests 571 passed, 3 xfailed; lint and structure checks clean; the workbook read back (headers, Summary formulas, Done dropdown on N5:N53).

## Not in this release
- The same three columns in the dated results workbook (it records a past run).
- Section 7.1 of TESTING-STEPS keeps its six columns (the utilities are in 7.0a).

## Open points
- **Deploy:** Railway recognition API and the Vercel review site.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (documentation and security backend tests 571 passed, 3 xfailed; ruff and structure checks clean) |
| Regression of this release | Pass |
| Security (S) cases | Pass (documentation only) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (18 December 2026) |
