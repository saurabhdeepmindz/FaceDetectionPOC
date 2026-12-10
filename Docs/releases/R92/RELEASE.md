# Release R92 - Terminal result block and the conformance pack (EPIC-API-05)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API05-012 | The result block for the terminal in verify and identify | S183 |
| US-API05-015 | The conformance pack | S184 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S183 | Result block, documents | 4 | **Done 2026-12-10** (backend 3864) |
| S184 | Conformance pack, document, run, close | 5 | **Done 2026-12-10** (Vitest 1337, Playwright 290, PostgreSQL 84) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Result block.** The `data` of every verify and identify reply now has `result`: `decision` (`matched` or `not_matched`), `reason` (empty for a match; `BELOW_THRESHOLD` for a verify non-match, `NO_MATCH_IN_GROUP` for an identify non-match), and a `message` and `hint` in plain text a terminal can show as they are. A non-match stays HTTP 200, so the terminal needs no second call. No attendance, shift or late-mark field exists in the reply, and a test fails if one appears. Existing fields are unchanged, so current integrations keep working.
- **Conformance pack.** `python -m scripts.conformance_check https://<address>` (with the key in the environment variable `FDAPI_CONFORMANCE_KEY`) runs 12 checks without any photo: liveness and readiness, the standard error envelope for no key, a wrong key, a bad body, a tenant named in the body and an unknown route; reply headers and the result block; rate-limit headers; erasing needs its own key scope; `/metrics` and the documentation page closed. It prints PASS or FAIL for each and exits non-zero on a failure. The key is never printed. The same checks run against the real application in the release tests, with deliberately broken replies to show each check can fail. The page for ABC is `Docs/conformance/CONFORMANCE-PACK.md`.
- **Run on the Railway test service** with a made-up key (no real key was at hand): 6 of 12 passed. The 6 that failed are the ones that need a real key (they got 401, as they should for a made-up key) and the documentation page check: **the test service has the documentation page switched on on purpose** (development profile). The production service must pass that check. Please run the pack with a real key once a tenant key exists.

## Not in this release, and why
- **The signed webhook** (US-API05-013): the LLD builds it only if ABC chooses the webhook way (Q-009); no answer yet.
- **Client certificate or signed request** and **the infrared option**: not asked for.
- **Real-photo acceptance** (accuracy, spoof) and **load runs**: need ABC photos and a sized server.

## Open points
- **Run the conformance pack with a real tenant key** (make one in the console on the test service, tick Recognition only).
- **Not measured:** accuracy and spoof detection on ABC pictures.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
Note: the first full Playwright run had one extra failure, `tenant-created.spec.ts` (TC-PLT01-011-E01, 289 passed). It passed on its own (5 of 5) and in a second full run (290 passed, the two known failures only); this release touched no console screen. Both runs are kept: `playwright-first-run.txt` and `playwright.txt`.

| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3864 passed, 0 skipped, 3 xfailed; Vitest 1337) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; the result block refuses extra fields; the conformance key is never printed; https only) |
| PostgreSQL 16 run (PA-01) | Pass (84 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
