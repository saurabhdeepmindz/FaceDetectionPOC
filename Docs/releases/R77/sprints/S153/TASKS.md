# Tasks R77 / S153 - The device API on the real database with stand-in parts

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R77 with the stand-in models on Railway".

- [x] Task 1: Baseline: run every test of S01 to S154 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R77.
  - Completed: 2026-12-09 - baseline = R77 gate (backend 3709, Vitest 1311, Playwright 284, PostgreSQL 79)

- [x] Task 2: Wire the enrol, verify and identify pipelines and the challenge service on the real database (stand-in model parts, switch `PIPELINE_STAND_INS`) (P0)  [US-API01-001, US-API02-001]
  - Tests first: `test_real_wiring.py` (`TC-API01-011-P02`)
  - Files: `apps/recognition_api/runtime/pipeline_wiring.py`, `real_wiring.py`, `main.py`, `asgi.py`, `libs/*/__init__.py`
  - Acceptance: with the switch on and a database the three calls are installed; without it they stay absent and answer 503.
  - Completed: 2026-12-09 - built

- [x] Task 3: Group size read from the database (own tenant and group only) and its PostgreSQL proof (P0)  [US-API02-004]
  - Tests first: `test_recognition_on_postgres.py` (`TC-API02-004-P03`)
  - Files: `vector_search/database.py`
  - Acceptance: counts current faces of active people of the group; another tenant's group reads 0.
  - Completed: 2026-12-09 - built

- [x] Task 4: The device API as a service of the deployment (port 8020) and its start, stop and status scripts (P0)  [US-API08-001]
  - Tests first: `test_deploy_files.py`
  - Files: `docker-compose.deploy.yml`, `start-stop-scripts/*`, `.env.deploy.example`
  - Acceptance: starts healthy next to the admin application; shown by status.
  - Completed: 2026-12-09 - built
