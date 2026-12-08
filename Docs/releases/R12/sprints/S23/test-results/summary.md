# Summary R12 / S23 - EPIC-SEC-01 security baseline: stories 012, 013, 014, 015 (7 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | 1483 passed, 3 xfailed; Vitest 88; Playwright 2 |
| 2 Door of the queues library | done, 2 tests |
| 3 TestCredentialStorage, TestTokenRandomness | done: S01 and S02 of story 013 pass (13 tests) |
| 4 Migration 0002 api_keys, idempotency_keys | done, 7 tests |
| 5 PasswordPolicy, CommonPasswordPolicy | done, 21 tests: S02 and S03 of story 014 pass |
| 6 Invitation link: model, repository, service | done, 27 tests: S02 of story 014 passes |
| 7 Migration 0001 account tables | done, 12 tests |
| 8 SessionCookieService | done, 12 tests: S02 of story 015 passes |
| 9 TestSessions, TestCookies | done: S01 and S02 of story 015 pass (19 tests, 1 named skip) |
| 10 Closing regression | 1596 passed, 1 skipped, 3 xfailed, 0 failed; Vitest 88; Playwright 2; none lost (+113 tests) |

Security gate: static rules (libs, apps) pass, secrets scan pass, structure checks pass, bandit no medium or high finding, dependency audit pass, SBOM pass (details in `security/gates.txt`). No front-end file changed.

Not run to the end: both new migrations (0001, 0002) were tested on SQLite only; the PostgreSQL 16 chain still needs the container (DEF-SEC-001/002).

Defect found: DEF-SEC-006 (migration 0004 names `idempotency_records`, the table is `idempotency_keys`); logged, not fixed inside the sprint.

Expected failures (3): incident-plan walk-through and threat-note review (owner rows), `TC-SEC01-005-S02` (S25).
Skipped (1): full sign-in flow check of `TC-SEC01-015-S02`, owned by S26 (SignInService).
