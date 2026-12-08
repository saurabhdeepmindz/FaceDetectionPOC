# Tasks R38 / S75 - Composition root: the sign-in and credential routes on a running app

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-07)**; `/dev` takes the first open task. This release was cut by the owner's instruction "as you recommend" (the open points of R37): the composition root first, then the second-factor set-up page whose cards moved here from the old S73 and S74.

- [x] Task 1: Baseline: run every test of S01 to S74 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 — baseline copied from S74 closing (2921 / 376 / 78)

- [x] Task 2: PerCallRepository: a repository that opens its own session for each call (P0)  [ST-SEC01-010-BE-04 (follow-up)]
  - Tests first: `libs/database/services/test_per_call_repository_service.py` and `tests/postgres/test_per_call_repository_on_postgres.py`: each call gets a fresh session, a success commits, an error rolls back and is raised, calls are not mixed
  - Files: `backend/libs/database/services/per_call_repository_service.py`
  - Acceptance: unit tests pass; the PostgreSQL run proves commit and rollback.
  - Completed: 2026-12-07 — PerCallRepositoryService with 7 unit tests and 2 PostgreSQL tests

- [x] Task 3: AuthComposition: services and routers built from settings, the cache and the platform session factory (P0)  [ST-LGN01-001-BE-14 (follow-up)]
  - Tests first: `apps/admin_api/composition/test_auth_composition.py`: every router builder gets its real services; no secret or key is read twice; the cache is in memory unless a cache link is set
  - Files: `backend/apps/admin_api/composition/auth_composition.py`, `apps/admin_api/composition/__init__.py`
  - Acceptance: unit tests pass; static and structure checks pass.
  - Completed: 2026-12-07 — AuthComposition builds login, code, link check, set password, app registration and me; 4 unit tests; doors completed (SessionAuthenticationService, session and app-factor repositories)

- [x] Task 4: create_app attaches the auth routes when a database link is set (P0)  [ST-SEC01-026-BE-06 (follow-up)]
  - Tests first: `apps/admin_api/test_main.py`: without a database link the app is as before; with one the login, code, link check, set-password, app-registration and `me` routes answer (not 404)
  - Files: `backend/apps/admin_api/main.py`
  - Acceptance: tests pass; the existing security-layer tests stay green.
  - Completed: 2026-12-07 — create_app attaches the routes with a platform database link or a factory; 3 tests; new setting platform_database_url

- [x] Task 5: PostgreSQL journey: invitation link to signed-in session through the real app (P0)  [PA-01]
  - Tests first: `tests/postgres/test_credential_journey_on_postgres.py`: link check, set password, app set-up, register (session cookies set), `me` gives the role, a second use of the link is refused
  - Files: `backend/tests/postgres/test_credential_journey_on_postgres.py`
  - Acceptance: the journey passes on PostgreSQL 16 with the app, platform and owner roles.
  - Completed: 2026-12-07 — 2 PostgreSQL journey tests through the real app (needs the console header on calls with a cookie, as the browser sends it); gate 35 passed

- [x] Task 6: Regression and close of the sprint: re-run every test of S01 to S75, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 — closing: backend 2935 passed; gates clean; summary.md written
