# Release R107 - Terminal head-turn step in the capture agent

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (10 December 2026)**. Change request: CR-FDAPI-0001 (the terminal step accepted by the owner on 10 December 2026).

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API03-019 | The capture agent follows the head-turn challenge | S213, S214 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S213 | Tests first and the building | 6 | **Done 10 December 2026** |
| S214 | Gate and close | 3 | **Done 10 December 2026** |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What changed
The gate PC program (capture agent) now handles the server's request for one head turn: it tells the person which way to turn, takes a longer burst while the head turns, and sends it with the one-time token, so a borderline real person is recognised instead of refused.

- Tests first: the agent follows a real challenge reply to the real complete-route body; unreadable challenge, failed turn, second challenge, ended token
- `ApiError` keeps the reply code and `details`; `ApiClient.complete_head_turn` and `complete_body`
- `CaptureAgent` follows `HEAD_TURN_CHALLENGE_REQUIRED` once: checks token and direction, tells the person which way to turn, takes 5 photos 0.4 s apart after a 1 s pause, sends them with the token
- A failed turn is shown as not recognised and never retried; an ended token asks for a new try; a second challenge is not followed
- The command line prints the instruction; README of the agent updated
- Contract tests in `tests/api/test_capture_agent_contract.py` (body accepted by the real schema, real error body read by the agent)

Only the agent for the USB camera is covered. Other terminals (the attendance terminal of ABC, whose make is not known: OI-002) must add the same step; the rules are in the integration guide, section 5 "Head turn".

## Not in this release
- A live preview or a spoken prompt (the instruction is printed text).
- Trying it with a real camera and a real person: not done here (no camera in the test run); the tests use a fake camera and a fake server, plus the real request schema and error body.
- Calibration of the turn size and timing on ABC's pictures (A5, pending).

## Open points
- The photo count (5) and timing (1 s pause, 0.4 s apart) are defaults until tried on a gate PC.
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Agent tests | Pass (capture-agent tests and the contract tests: 35 passed) |
| Full backend, scripts and security suites | See `sprints/S214/test-results/summary.md` |
| Vitest and Playwright | Not re-run (no console change) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (10 December 2026) |
