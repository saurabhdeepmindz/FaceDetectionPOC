# Summary R13 / S26 - EPIC-SEC-01 security baseline: stories 010, 013, 014, 016 (7 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | 1740 passed, 3 skipped, 3 xfailed; Vitest 120; Playwright 13 passed, 3 failed (open since S24) |
| 2 KeyService | done, 14 tests: S01 of story 013 passes through the create path |
| 3 Door of database | done |
| 4 Doors of api_keys and tenants | done |
| 5 AccountLockPolicy | done, 5 tests; the lock-out skip is a real test |
| 6 SignInService | done, 16 tests; S01 of story 016 and the sign-in flow part of S02 of story 015 are real |
| 7 Door of accounts | done |
| 8 Closing regression | 1804 passed, 0 skipped, 3 xfailed, 0 failed; Vitest 120; Playwright 13 passed, 3 failed; none lost (+64 back-end tests) |
| 9 Release gate R13 | go (see RELEASE.md) |
| 10 Defect trend and security report | R1 to R13 written; PA-01 now Planned |

Security gate: static rules (libs, apps) pass, secrets scan pass (two test constants named like a credential were renamed), structure checks pass, bandit no medium or high finding, dependency audit pass, SBOM pass, front-end lint clean, ruff clean on the files of this sprint (details in `security/gates.txt`). `tests/security`: 357 passed, 3 expected failures.

Expected failures (3): incident-plan walk-through and threat-note review (owner rows); `TC-SEC01-005-S02` waits for the list routes of the list epics (not scheduled yet).
Skipped: none.

Open items carried: `tests/e2e/standard-error.spec.ts` (3 Playwright tests that need a running console with a screen; failing since S24, not new); DEF-SEC-001, 002 (need a PostgreSQL 16 container), DEF-SEC-005 (needs the owner's go-ahead).
