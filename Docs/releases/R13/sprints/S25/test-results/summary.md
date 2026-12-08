# Summary R13 / S25 - EPIC-SEC-01 security baseline: stories 005, 006, 010, 011, 014, 015 (7 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | 1676 passed, 2 skipped, 3 xfailed; Vitest 88; Playwright 13 |
| 2 Door of cache | done |
| 3 PasswordService | done, 9 tests |
| 4 TestLockout, TestPasswordPolicy, TestResetLinks | done: S01, S02, S03 of story 014 pass (13 tests, 1 named skip) |
| 5 ApiClient | done, 14 Vitest tests |
| 6 PageQuerySchema | done, 3 tests |
| 7 Door of common | done |
| 8 SafeQueryService | done, 7 unit tests + S01 of story 006 for every hostile string |
| 9 ConfirmWithReason | done, 7 Vitest tests |
| 10 Closing regression | 1740 passed, 3 skipped, 3 xfailed, 0 failed; Vitest 120; Playwright 13 passed; none lost (+64 back-end, +32 Vitest) |

Security gate: static rules (libs, apps) pass, secrets scan pass, structure checks pass (back end and front end), bandit no medium or high finding, dependency audit pass, SBOM pass, front-end lint clean (details in `security/gates.txt`). Ruff is clean on the files of this sprint.

Expected failures (3): incident-plan walk-through and threat-note review (owner rows); `TC-SEC01-005-S02` now waits for the list epics (`PageQuerySchema` is built, but no list route exists yet).
Skipped (3), all owned by S26: the policy-level lock-out check (`AccountLockPolicy`), the sign-in flow check of `TC-SEC01-015-S02` and the same-message check of `TC-SEC01-016-S01` (both `SignInService`).

Open item, not new in this sprint: `tests/e2e/standard-error.spec.ts` (3 Playwright tests, `@status elaborated`, header says "Not yet run") fails because it needs a running console with a screen that calls the API; the same 3 failed in the closing run of S24 (`playwright.txt` there) and the S24 summary listed only the passes. It stays open until the first screen epic gives that spec a page to run against.

Process note: to see a totals line, run pytest with the project defaults (`--import-mode=importlib`); `-o addopts=` alone breaks collection of same-named test files.
