# S76 test summary (2026-12-07)

| Suite | Baseline (closing S75) | Closing S76 |
|---|---|---|
| Backend pytest | 2935 passed, 2 skipped, 3 xfailed | same (back end unchanged) |
| Vitest | 376 | 400 (24 new: hook 10, page 7, route 5, page file 2) |
| Playwright | 78 passed, 2 known failures, 1 skipped | 86 passed, same 2 known failures, 1 skipped (8 new: 7 set-up, 1 UX) |
| PostgreSQL gate | 35 passed | 35 passed |

Gates: lint, structure, typecheck, npm audit (0), static rules, secrets scan, bandit — all pass.

Not built: the QR picture (Task 3). The package that would draw it was not added (the permission check refused the install); the page shows the key to type in groups of four and takes a `picture` slot, so the picture can be added without touching the page or the route.

Result: no test lost.
