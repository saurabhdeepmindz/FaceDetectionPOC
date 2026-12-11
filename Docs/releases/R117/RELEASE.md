# Release R117 - Capture agent: flash-colour step, and a safe flash challenge id

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (11 December 2026)**, code-complete and local; not yet pushed or deployed. Change request: CR-FDAPI-0002 addendum. Built after the owner said "Start with item 2, then 1, 3 and 5" from the list of epics that can be completed.

## Scope
| Story | Title | Epic | Sprints |
|---|---|---|---|
| US-API03-022 | Capture agent: flash-colour step, and a safe flash challenge id | EPIC-API-03 | S231, S232 |

Requirement (FRD addendum v0.11, Suggested until ABC confirms):
- FR-017.11: The capture agent shall, when a challenge asks for flash colours, show each colour full screen in turn, take one photo per colour and send the photos in the order of the colours; a challenge id for flash colours starts with `fl-` and no plain id does.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S231 | Tests first and the building | 3 | **Done 11 December 2026** |
| S232 | Gate and close | 2 | **Done 11 December 2026** |

## What changed
R114 made the burst check measure the face's response to flash colours but no terminal could ask for them. The capture agent now has a --flash flag: it asks for a flash challenge (POST /v1/sessions/challenge?flash=true), shows each colour on a full-screen window (tkinter, closed in every case), waits 0.35 s and takes one photo per colour. A bug from R114 was found by the contract test and fixed: a flash id began with `fl.`, which the identify request schema refuses; it now begins with `fl-`, and plain ids can never begin with it. The stand-alone live-person route also passes the id to the check, so the flash rule works there too.

Files: capture-agent/fdapi_agent/{flash_screen,agent,api_client,cli}.py, README.md, tests; backend libs/liveness/services/challenge_service.py, libs/pipeline/services/liveness_only_pipeline_service.py, tests/api/test_capture_agent_contract.py

Tests: Capture agent 42 passed (12 new); backend: flash id wiring C05, C06, standalone J13, J14, contract TestFlashContract

## Recommendations this release is built on
- R-20 A flash challenge id starts with `fl-` (the request schema only allows letters, digits, `_` and `-`); the flash step in the agent is opt-in (`--flash`), so no gate PC changes until it is asked for.

## Not in this release
- Threshold tuning on ABC pictures (A5): still blocked on the pictures.

## Open points
- The flash step has not been run on a real screen with a real camera and person, nor against a real replay attack. It needs tkinter (not on every minimal server). Railway still runs the R114 code with the `fl.` id until a redeploy.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 4149 passed, 3 xfailed (libs, apps, tests, scripts); capture agent 42 passed; Vitest 1357 passed; structure checks pass for backend and front end) |
| Regression of this release | Pass (see Tests above) |
| Security (S) cases | Pass (secrets scan, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Not run for R117 to R120 (no Docker on this PC); needed for migration 0036 (R120) |
| Playwright | Not re-run |
| Real models and real people | Not run on real attack material or real flash captures |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** for local use (11 December 2026); the PostgreSQL run comes before a deploy of R120 |
