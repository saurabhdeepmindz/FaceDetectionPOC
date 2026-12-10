# Tasks R80 / S159 - Real face parts

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R80 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S158 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R79.
  - Completed: 2026-12-09 - baseline = R79 gate (backend 3730, Vitest 1313, Playwright 286, PostgreSQL 80)

- [x] Task 2: Make a fresh one-time invitation link for the first administrator without mailing it (older open link cancelled; refused once accepted) (P0)  [US-PLT01-015]
  - Tests first: `test_invitation_api.py` (`TC-PLT01-015-J01`, `P01`, `S01`, `S02`)
  - Files: `invitation_service.py`
  - Acceptance: the token is returned to the caller only; 409 ALREADY_ACCEPTED; 404 no administrator.
  - Completed: 2026-12-09 - built

- [x] Task 3: Route POST /admin/v1/tenants/{id}/invitation/link (Super Administrator only, never cached) (P0)  [US-PLT01-015]
  - Tests first: `test_invitation_api.py`
  - Files: `tenants_router.py`, `tenant_composition.py`
  - Acceptance: returns the console link and 7 valid days; other roles get 403.
  - Completed: 2026-12-09 - built

- [x] Task 4: Audit entry `invitation_link_shown` naming the actor and the tenant, never the token (P0)  [US-PLT01-015]
  - Tests first: `TC-PLT01-015-S01`
  - Files: `invitation_service.py`, `tenant_composition.py`
  - Acceptance: the action log shows who made a link and when.
  - Completed: 2026-12-09 - built
