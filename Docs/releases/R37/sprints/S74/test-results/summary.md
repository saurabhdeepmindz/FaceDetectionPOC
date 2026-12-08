# S74 test summary (2026-12-07)

| Suite | Baseline (closing S73) | Closing S74 |
|---|---|---|
| Backend pytest | 2918 passed, 2 skipped, 3 xfailed | 2921 passed, 2 skipped, 3 xfailed |
| Vitest | 360 | 376 (16 new: token reader 8, route 6, page file 2) |
| Playwright | 69 passed, 2 known failures, 1 skipped | 78 passed, same 2 known failures, 1 skipped (9 new: 7 set-password, 2 UX) |
| PostgreSQL gate | 29 passed | 31 passed (2 new: set password all-or-nothing) |

Gates: static rules, secrets scan, structure, bandit, lint, typecheck, npm audit (0) — all pass.

Findings on the way (both fixed in this sprint):
- The pre-sign-in reads must run under the same role as the writes: row security hides `admin_users` from the app role, so a read outside the unit of work found no person. The service now does the read inside the unit of work.
- The page file first lacked the public shell (card ran the full width); the UX test caught it.

Note for R38: the app role cannot `SET ROLE fdapi_platform`; the composition root must give the pre-sign-in services a platform-connection session factory.

Result: no test lost. Go.
