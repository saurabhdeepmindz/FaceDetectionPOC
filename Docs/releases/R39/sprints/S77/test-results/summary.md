# S77 test summary (2026-12-07)

| Suite | Baseline (closing S76) | Closing S77 |
|---|---|---|
| Backend pytest | 2935 passed, 2 skipped, 3 xfailed | same (back end unchanged) |
| Vitest | 400 | 428 (28 new: QR picture 5, menu items 7, shell 5, layout route 5, coming soon 1, layout 2, ... ) |
| Playwright | 86 passed, 2 known failures, 1 skipped | 95 passed, same 2 known failures, 1 skipped (9 new: 7 console frame, 2 UX) |
| PostgreSQL gate | 35 passed | not re-run (back end unchanged); run at the release gate |

Gates: lint, structure, typecheck, npm audit (0 vulnerabilities with `qrcode-generator` 2.0.4 added), static rules, secrets scan, bandit — all pass.

Findings on the way: the back end has no `/admin/v1/auth/logout` or `/refresh` route yet (the session service exists, the route cards were left for later); the Sign out button calls the logout path and, as designed, clears the screen state and opens sign-in even when the call fails. The routes are added in S78.

Result: no test lost. Go.
