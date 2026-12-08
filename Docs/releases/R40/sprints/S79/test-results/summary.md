# S79 test summary (2026-12-08)

| Suite | Baseline (closing S78) | Closing S79 |
|---|---|---|
| Backend pytest | 2968 passed, 0 skipped, 3 xfailed | 3034 passed, 0 skipped, 3 xfailed (66 new) |
| Vitest | 437 | 437 (no screen changed) |
| Playwright | 95 passed, 2 known failures, 1 skipped | same |
| PostgreSQL gate | 36 passed | 37 passed (new recovery journey; migration 0018 runs up, down, up) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher over libs, apps, config, scripts), ruff (I, F) — all pass.

## New tests (66)
Enums 2, rule L-D3 7, repository 5, request service 7, request body 11, approval service 9, the two refusals 1, refused-approval audit 1, routes 12, approval values 8, app-reset link used up 3.

## Defect found by running the whole stack (fixed in this sprint)
An app-reset or combined-reset link was never used up: the password step leaves a `both` link open so the app step can follow, and the registration did not mark it afterwards, so the link could be opened again after the reset was done. `MfaEnrolmentService.register` now uses it up (3 unit tests; the PostgreSQL recovery journey asserts the second use answers 410).

## Noted, not changed
`PasswordService.request_reset` (S-1xx, earlier) issues a link with no approver. No route calls it. It should be removed in a clean-up so nobody wires it by mistake (change list item 127).

Result: no test lost. Go.
