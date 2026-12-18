# Release R130 - Swagger shows what to type: field meanings, allowed values and a ready example body for each call

Version 0.1 - cut 18 December 2026. Customer: ABC (placeholder). Status: **Built and tested; Swagger on Railway changes only when the recognition API is deployed** (deployment not yet done). Asked by the owner while reading the customer testing checklist: Swagger filled every body with `null` and the word "string", which does not work and does not say what to enter.

## Scope
| Story | Title | Epic | Sprint |
|---|---|---|---|
| US-SEC01-026 | Swagger page usable by a person: field texts and example bodies | EPIC-SEC-01 | S255 |

## What changed
- **Every request field** of enrol, verify, identify, liveness, inspect-frame and challenge-complete now carries a plain-words meaning (allowed characters, lengths and ranges, what null means) and an example value.
- **Edit Value box:** each call starts with a ready example body (for example `{"external_user_id": "E-001", "full_name": "Person One", "group_id": "site-1", "frames": [...]}`) instead of `null` and "string". The photo text in the example is a short placeholder; a real call needs real photos written as base64 (see the customer testing sheet "How to send a photo").
- **Challenge:** the `flash` query value is described (`?flash=true`; no body). **Erase:** the call now has a title and text, and the person id in the address is described; it needs a key with the erase permission.
- The same wording is in `Docs/customer-testing/TESTING-CHECKLIST.xlsx` (one sheet per call: Enrol, Verify, Identify, Inspect frame, Liveness, Challenge, Challenge-complete, Erase), with an Example column.
- `Docs/openapi/recognition-api.json` and the static Swagger page `Docs/openapi/index.html` were exported again (admin API file unchanged).

Files: backend apps/recognition_api/documentation/openapi_field_docs.py (new), openapi_enrichment.py (one call added), test_openapi_field_docs.py (new). No route, schema rule or behaviour changed; no migration.

Tests: three new tests (every documented field has a meaning and an example; every example body uses real fields of its schema; the flash and erase inputs are described). Documentation and security backend tests 573 passed, 3 xfailed; lint and structure checks clean.

## Not in this release
- Real photos in the example (too long for a page; the checklist sheet explains base64).
- Swagger texts for the admin API and for the telemetry calls (they have no body).
- `identify-multi`: the call is documented as before; its fields have no new texts yet.

## Open points
- **Deploy:** the live Swagger at the Railway recognition API shows the new texts only after the recognition API is deployed; the review site (Vercel) shows them after its next deploy.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (documentation and security backend tests 573 passed, 3 xfailed; ruff and structure checks clean) |
| Regression of this release | Pass |
| Security (S) cases | Pass (documentation only; production still answers 404 for /docs) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (18 December 2026) |
