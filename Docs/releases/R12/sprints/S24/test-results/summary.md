# Summary R12 / S24 - EPIC-SEC-01 security baseline: stories 005, 008, 010, 016 (7 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | 1596 passed, 1 skipped, 3 xfailed; Vitest 88; Playwright 2 |
| 2 MfaService | done, 22 tests: S02 of story 016 passes |
| 3 TestSignInMessages, TestMfa | done: S01 and S02 of story 016 pass (14 tests, 1 named skip) |
| 4 SessionStorageSpec | done, 11 Playwright tests |
| 5 ListQueryModel | done, 7 tests (unit level of S02 of story 005) |
| 6 ImagePayloadSchema | done, 25 tests |
| 7 Door of ml_runtime | done, 3 tests |
| 8 IdempotencyDependency | done, 8 tests |
| 9 Closing regression | 1675 passed, 2 skipped, 3 xfailed, 0 failed; Vitest 88; Playwright 13; none lost (+79 back-end tests) |
| 10 Release gate R12 | go (see RELEASE.md); 1676 passed after the DEF-SEC-006 fix |

Security gate: static rules (libs, apps) pass, secrets scan pass, structure checks pass, bandit no medium or high finding, dependency audit pass, SBOM pass, front-end lint clean (details in `security/gates.txt`). Two findings were fixed in the sprint: a test constant named like a credential (secrets scan) and a file import that skipped a library door (rule B17).

Fixed at the gate: DEF-SEC-006 (migration 0004 named `idempotency_records`, the table is `idempotency_keys`), with a test that every name in the row-level-security list is a table made by an earlier migration.

Expected failures (3): incident-plan walk-through and threat-note review (owner rows), `TC-SEC01-005-S02` (S25, needs a list route).
Skipped (2), both owned by S26 (SignInService): the full sign-in flow check of `TC-SEC01-015-S02` and the same-message check of `TC-SEC01-016-S01`.
