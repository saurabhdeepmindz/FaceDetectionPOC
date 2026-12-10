# Tasks R75 / S149 - Policy changes in the Audit Log Viewer

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R75 as you recommend" (policy-change section agreed on 9 December).

- [x] Task 1: Baseline: run every test of S01 to S148 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R74.
  - Completed: 2026-12-09 - baseline = R74 gate (backend 3699, Vitest 1295, Playwright 282, PostgreSQL 78)

- [x] Task 2: Read of the policy changes: repository, service (12 months, tenant roles only), route `GET /admin/v1/logs/policy-changes` (P0)  [US-TEN06-004]
  - Tests first: `test_policy_change_query_service.py` (`TC-TEN06-004-P01`, `S01`), `test_logs_router.py` (`TC-TEN06-004-J01`, `S02`)
  - Files: `libs/audit/repositories/policy_change_read/*`, `policy_change_query_service.py`, `logs_router.py`, `logs_composition.py`
  - Acceptance: who, field, old, new and when, newest first; platform people refused; no session 401.
  - Completed: 2026-12-09 - built

- [x] Task 3: PostgreSQL proof of the read (own tenant only, the name of the person, 12 months) (P0)  [US-TEN06-004]
  - Tests first: `test_policy_changes_on_postgres.py` (`TC-TEN06-004-P02`)
  - Files: same
  - Acceptance: another tenant sees none; other events left out.
  - Completed: 2026-12-09 - built

- [x] Task 4: The Policy changes section of the Audit Log Viewer (P0)  [US-TEN06-004]
  - Tests first: `policyChanges.types.test.ts`, `policyChanges.service.test.ts`, `PolicyChangesSection.test.tsx` (`TC-TEN06-004-F01` to `F03`), `audit-log.spec.ts` (`TC-TEN06-004-J30`)
  - Files: `monitoring/**`
  - Acceptance: a Viewer and an Administrator read who changed which value, from what to what, and when.
  - Completed: 2026-12-09 - built
