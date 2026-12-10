# Tasks R69 / S137 - Images and compose

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go deploy readiness".

- [x] Task 1: Baseline: run every test of S01 to S136; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R68.
  - Completed: 2026-12-09 - baseline = R68 gate (backend 3614 / Vitest 1267 / Playwright 275 + 2 known + 1 skipped / PostgreSQL 73)

- [x] Task 2: Admin API liveness route `GET /health/live` (public, no data) (P0)  [US-API08-001]
  - Tests first: `test_health_router.py` (`TC-API08-001-J01`, `J02`)
  - Files: `routers/health/*`, `main.py`
  - Acceptance: answers {"status":"live"} without a sign-in; the app serves it.
  - Completed: 2026-12-09 - route added; it was listed as public but not served

- [x] Task 3: Backend image also runs the admin API and the first-admin script (P0)  [US-API08-001]
  - Tests first: `test_deploy_files.py` (`TC-API08-001-J03`)
  - Files: `backend/Dockerfile`
  - Acceptance: same image, other command; non-root; health check.
  - Completed: 2026-12-09 - seed script copied into the image

- [x] Task 4: Console image: standalone Next build, non-root, health check (P0)  [US-API08-001]
  - Tests first: `test_deploy_files.py` (`TC-API08-001-J04`)
  - Files: `frontend/Dockerfile`, `frontend/.dockerignore`, `next.config.ts`
  - Acceptance: the API address is fixed at build time; the image holds no secret.
  - Completed: 2026-12-09 - output standalone

- [x] Task 5: Deployment compose and the names-only settings file (P0)  [US-API08-001]
  - Tests first: `test_deploy_files.py` (`TC-API08-001-J05` to `J08`)
  - Files: `docker-compose.deploy.yml`, `.env.deploy.example`, `.gitignore`, `.dockerignore`
  - Acceptance: only local ports; secrets by name; migrations first; documentation closed.
  - Completed: 2026-12-09 - five services
