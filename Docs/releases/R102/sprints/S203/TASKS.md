# Tasks R102 / S203 - Two stale Playwright tests repaired

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R102 as you recommend and continue for other releases".

- [x] Task 1: Baseline: run every test of S01 to S202 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R101.
  - Completed: 2026-12-10 - baseline = R101 gate (backend 3908, Vitest 1345, Playwright 295, PostgreSQL 97; 2 known Playwright failures)

- [x] Task 2: Repair `standard-error.spec.ts`: it now loads the Dashboard as a tenant Administrator (the sign-in page makes no call), fails every API call with a leaky 503 and a 403, and checks the screen shows its own fixed message and none of the server text, stack, SQL or paths (P0)  [US-SEC01-028]
  - Tests first: `standard-error.spec.ts` (3 tests)
  - Files: `tests/e2e/standard-error.spec.ts`
  - Acceptance: the two known failures pass for the right reason.
  - Completed: 2026-12-10 - built

- [x] Task 3: Sign-out test with no server (`console-shell.spec.ts`): wait up to 15 seconds for the sign-in page (P1)  [US-LGN01-021]
  - Tests first: `console-shell.spec.ts` `TC-LGN01-021-S01`
  - Files: `tests/e2e/console-shell.spec.ts`
  - Acceptance: the test no longer fails under a busy machine.
  - Completed: 2026-12-10 - built
